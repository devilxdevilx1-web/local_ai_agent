import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application


def solve_math(query: str) -> dict:
    """
    Main entry point. Tries to figure out what math operation to do
    based on the query text, then does it.
    
    Returns a dict with:
      - success (bool)
      - result (str) — the final answer
      - steps (list of str) — the working shown step by step
      - error (str) — only present if success is False
    """
    query_lower = query.lower()

    try:
        # Decide which operation to perform
        if any(w in query_lower for w in ["derivative", "differentiate", "diff"]):
            return _differentiate(query)
        elif any(w in query_lower for w in ["integral", "integrate", "antiderivative"]):
            return _integrate(query)
        elif any(w in query_lower for w in ["solve", "equation", "="]):
            return _solve_equation(query)
        elif any(w in query_lower for w in ["simplify", "expand", "factor"]):
            return _simplify(query)
        else:
            # Default: try to evaluate the expression
            return _evaluate(query)

    except Exception as e:
        return {
            "success": False,
            "result": "",
            "steps": [],
            "error": f"Could not process: {str(e)}"
        }


def _parse_expression(expr_str: str):
    """
    Convert a string like 'x^2 + 2*x + 1' into a SymPy expression.
    Handles both x^2 and x**2 notation.
    """
    # Replace ^ with ** (Python power operator)
    expr_str = expr_str.replace("^", "**")

    transformations = standard_transformations + (implicit_multiplication_application,)
    return parse_expr(expr_str, transformations=transformations)


def _extract_expression(query: str) -> str:
    """
    Extract the math expression from a natural language query.
    Strips instruction words AND trailing natural language clauses.
    """
    import re

    # Remove leading instruction phrases
    for phrase in [
        "find the derivative of", "find the integral of",
        "differentiate", "integrate", "solve", "simplify",
        "expand", "factor", "calculate", "evaluate",
        "graph", "plot", "visualize", "visualise"
    ]:
        query = re.sub(rf'\b{re.escape(phrase)}\b', '', query, flags=re.IGNORECASE)

    # Remove trailing natural language clauses after "and"
    # e.g. "and visualize the polynomial", "and plot it"
    query = re.sub(r'\band\b.*$', '', query, flags=re.IGNORECASE)

    # Remove leftover words that aren't math (letters-only words 3+ chars
    # that aren't known math functions)
    math_words = {
        'sin', 'cos', 'tan', 'log', 'exp', 'sqrt', 'abs',
        'pi', 'inf', 'mod', 'div'
    }
    tokens = query.split()
    cleaned = []
    for token in tokens:
        # Keep token if it contains any digit, operator, or parenthesis
        if re.search(r'[\d\+\-\*\/\^\(\)\=\.]', token):
            cleaned.append(token)
        # Keep known math words
        elif token.lower() in math_words:
            cleaned.append(token)
        # Keep single letters (variables like x, y)
        elif len(token) == 1 and token.isalpha():
            cleaned.append(token)
        # Drop everything else ("the", "polynomial", "it", etc.)

    return ' '.join(cleaned).strip()


def _solve_equation(query: str) -> dict:
    """Solve an equation for x."""
    x = sp.Symbol('x')
    steps = []

    # Extract the equation part
    expr_text = _extract_expression(query)
    steps.append(f"Parsing expression: {expr_text}")

    # Handle equations with "=" sign
    if "=" in expr_text:
        parts = expr_text.split("=")
        lhs = _parse_expression(parts[0].strip())
        rhs = _parse_expression(parts[1].strip())
        equation = sp.Eq(lhs, rhs)
        steps.append(f"Equation: {lhs} = {rhs}")
    else:
        # Assume "expression = 0"
        lhs = _parse_expression(expr_text)
        equation = sp.Eq(lhs, 0)
        steps.append(f"Assuming equation equals zero: {lhs} = 0")

    # Solve
    solutions = sp.solve(equation, x)
    steps.append(f"Applying algebraic solver...")

    if not solutions:
        return {
            "success": True,
            "result": "No real solutions found.",
            "steps": steps,
            "expression": str(lhs)
        }

    # Format solutions nicely
    solution_strs = [str(sp.simplify(s)) for s in solutions]
    result = "x = " + ", ".join(solution_strs)

    # Verification
    steps.append("Verification:")
    for sol in solutions:
        check = equation.subs(x, sol)
        steps.append(f"  Substituting x = {sol}: {sp.simplify(check)}")

    return {
        "success": True,
        "result": result,
        "steps": steps,
        "expression": str(lhs),
        "solutions": solution_strs
    }


def _differentiate(query: str) -> dict:
    """Find the derivative of an expression."""
    x = sp.Symbol('x')
    steps = []

    expr_text = _extract_expression(query)
    expr = _parse_expression(expr_text)
    steps.append(f"Expression: {expr}")

    derivative = sp.diff(expr, x)
    steps.append(f"Applying differentiation rules...")

    simplified = sp.simplify(derivative)
    steps.append(f"Simplifying result...")

    return {
        "success": True,
        "result": f"d/dx [{expr}] = {simplified}",
        "steps": steps,
        "expression": str(expr),
        "derivative": str(simplified)
    }


def _integrate(query: str) -> dict:
    """Find the indefinite integral of an expression."""
    x = sp.Symbol('x')
    steps = []

    expr_text = _extract_expression(query)
    expr = _parse_expression(expr_text)
    steps.append(f"Expression: {expr}")

    integral = sp.integrate(expr, x)
    steps.append(f"Applying integration rules...")

    return {
        "success": True,
        "result": f"∫ {expr} dx = {integral} + C",
        "steps": steps,
        "expression": str(expr),
        "integral": str(integral)
    }


def _simplify(query: str) -> dict:
    """Simplify, expand, or factor an expression."""
    x = sp.Symbol('x')
    steps = []
    query_lower = query.lower()

    expr_text = _extract_expression(query)
    expr = _parse_expression(expr_text)
    steps.append(f"Original: {expr}")

    if "expand" in query_lower:
        result_expr = sp.expand(expr)
        operation = "Expanded"
    elif "factor" in query_lower:
        result_expr = sp.factor(expr)
        operation = "Factored"
    else:
        result_expr = sp.simplify(expr)
        operation = "Simplified"

    steps.append(f"Applying {operation.lower()} operation...")

    return {
        "success": True,
        "result": f"{operation}: {result_expr}",
        "steps": steps,
        "expression": str(expr)
    }


def _evaluate(query: str) -> dict:
    """Evaluate a mathematical expression numerically."""
    steps = []

    expr_text = _extract_expression(query)
    expr = _parse_expression(expr_text)
    steps.append(f"Expression: {expr}")

    # Try numerical evaluation
    try:
        numeric = float(expr.evalf())
        steps.append("Evaluating numerically...")
        return {
            "success": True,
            "result": f"{expr} = {numeric}",
            "steps": steps,
            "expression": str(expr)
        }
    except Exception:
        # Fall back to symbolic simplification
        simplified = sp.simplify(expr)
        return {
            "success": True,
            "result": f"Simplified: {simplified}",
            "steps": steps,
            "expression": str(expr)
        }