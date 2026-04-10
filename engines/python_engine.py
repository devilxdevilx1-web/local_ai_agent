import sys
import io
import traceback
import re
import tempfile
import os

# ==============================
# SECURITY CONFIG
# ==============================

BLOCKED_MODULES = {
    "os", "sys", "subprocess", "shutil", "socket",
    "pathlib", "glob", "tempfile", "signal",
    "multiprocessing", "threading", "asyncio",
    "importlib", "builtins", "ctypes", "pickle",
    "shelve", "dbm", "sqlite3"
}

# 🔥 IMPORTANT: allow __import__
BLOCKED_BUILTINS = {
    "open", "exec", "eval",
    "compile", "globals", "locals", "vars",
    "dir", "getattr", "setattr", "delattr",
    "breakpoint", "input"
}

# ==============================
# CODE EXTRACTION
# ==============================

def extract_code(text: str) -> str:
    pattern = r"```(?:python)?\s*\n(.*?)```"
    matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)

    code = matches[0] if matches else text

    cleaned = []
    for line in code.splitlines():
        line = line.strip()

        if not line:
            continue
        if "Traceback" in line:
            continue
        if "ERROR" in line:
            continue
        if "❌" in line:
            continue

        cleaned.append(line)

    return "\n".join(cleaned)

# ==============================
# MAIN EXECUTION
# ==============================

def run_code(code: str) -> dict:

    safety_check = _check_safety(code)
    if not safety_check["safe"]:
        return {
            "success": False,
            "output": "",
            "error": f"🚫 {safety_check['reason']}",
            "plot_path": None
        }

    safe_globals = _create_safe_namespace()

    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()

    plot_path = None

    try:
        # Reset matplotlib
        if "plt" in safe_globals:
            safe_globals["plt"].clf()
            safe_globals["plt"].close("all")

        # Execute
        exec(code, safe_globals)

        # Save plot ONLY if something drawn
        if "plt" in safe_globals and safe_globals["plt"].get_fignums():
            tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
            plot_path = tmp_file.name
            tmp_file.close()

            safe_globals["plt"].savefig(plot_path, dpi=150, bbox_inches='tight')
            safe_globals["plt"].close()

        output = buffer.getvalue()

        return {
            "success": True,
            "output": output if output else "✅ Code executed successfully",
            "error": "",
            "plot_path": plot_path
        }

    except Exception:
        return {
            "success": False,
            "output": buffer.getvalue(),
            "error": traceback.format_exc(),
            "plot_path": None
        }

    finally:
        sys.stdout = old_stdout


# ==============================
# SAFETY CHECK
# ==============================

def _check_safety(code: str) -> dict:

    for module in BLOCKED_MODULES:
        if re.search(rf"\b(import|from)\s+{module}\b", code):
            return {"safe": False, "reason": f"Import '{module}' blocked"}

    for func in BLOCKED_BUILTINS:
        if re.search(rf"\b{func}\s*\(", code):
            return {"safe": False, "reason": f"Use '{func}()' blocked"}

    # Only block dangerous dunder
    dangerous_dunders = [
        "__subclasses__",
        "__bases__",
        "__globals__",
        "__code__",
        "__closure__"
    ]

    for d in dangerous_dunders:
        if d in code:
            return {"safe": False, "reason": f"Use '{d}' blocked"}

    return {"safe": True, "reason": ""}


# ==============================
# SAFE ENVIRONMENT
# ==============================

def _create_safe_namespace() -> dict:
    import math

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    safe_builtins = {
        "__import__": __import__,  # 🔥 REQUIRED
        "print": print,
        "range": range,
        "len": len,
        "list": list,
        "dict": dict,
        "set": set,
        "tuple": tuple,
        "str": str,
        "int": int,
        "float": float,
        "bool": bool,
        "abs": abs,
        "round": round,
        "min": min,
        "max": max,
        "sum": sum,
        "sorted": sorted,
        "enumerate": enumerate,
        "zip": zip,
    }

    namespace = {
        "__builtins__": safe_builtins,
        "math": math,
        "plt": plt,
    }

    try:
        import numpy as np
        namespace["np"] = np
    except ImportError:
        pass

    return namespace