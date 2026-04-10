from engines.math_engine import solve_math
from engines.python_engine import run_code, extract_code
from llm.local_llm import generate_response


def solve_and_plot(query: str) -> dict:
    """
    Improved combined engine:
    - Robust plotting
    - Better LLM prompt
    - Uses python_engine plot output (no hardcoded path)
    """

    try:
        # ==============================
        # STEP 1: Solve math
        # ==============================
        print("  [combined] Solving math...")
        math_result = solve_math(query)

        if not math_result["success"]:
            return {
                "success": False,
                "math_result": math_result,
                "plot_path": None,
                "code_used": "",
                "error": f"Math failed: {math_result.get('error')}"
            }

        # Extract usable info
        expression = math_result.get("expression") or "x**2"
        solutions = math_result.get("solutions", [])

        # ==============================
        # STEP 2: Generate plotting code
        # ==============================
        print("  [combined] Generating plot code...")

        prompt = f"""
You are an expert Python visualization assistant.

Task:
Generate clean Python code to plot the function.

Function:
{expression}

Solutions:
{solutions}

STRICT RULES:
- Use matplotlib (plt is already available)
- Use numpy as np
- DO NOT import matplotlib again
- DO NOT use plt.show()
- MUST create a plot using plt.plot()
- MUST mark solutions with red dots
- MUST include:
    plt.figure()
    plt.grid()
    plt.title()
    plt.xlabel()
    plt.ylabel()

Return ONLY Python code inside ```python ``` block.
"""

        code_response = generate_response(prompt)
        plot_code = extract_code(code_response)

        # ==============================
        # STEP 3: Execute code
        # ==============================
        print("  [combined] Running plot code...")
        run_result = run_code(plot_code)

        if not run_result["success"]:
            return {
                "success": False,
                "math_result": math_result,
                "plot_path": None,
                "code_used": plot_code,
                "error": f"Plot failed:\n{run_result['error']}"
            }

        # ==============================
        # STEP 4: Return result
        # ==============================
        return {
            "success": True,
            "math_result": math_result,
            "plot_path": run_result.get("plot_path"),
            "code_used": plot_code,
            "error": ""
        }

    except Exception as e:
        return {
            "success": False,
            "math_result": {},
            "plot_path": None,
            "code_used": "",
            "error": str(e)
        }