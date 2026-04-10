from llm.local_llm import classify_query

# These are keyword lists — if we find these words in the query,
# we already know the type without asking the LLM (faster!)


# Add this new list at the top with the other keyword lists
LEARN_KEYWORDS = [
    "teach me", "explain", "what is", "how does", "show me",
    "learn", "tutorial", "example of", "how do i use",
    "what are", "decorator", "generator", "closure", "iterator",
    "lambda", "comprehension", "async", "dataclass", "dunder",
    "context manager", "exception", "inheritance", "polymorphism",
    "functools", "design pattern", "type hint", "asyncio"
]
MATH_KEYWORDS = [
    "solve", "equation", "derivative", "integral", "differentiate",
    "integrate", "simplify", "factor", "expand", "calculate",
    "algebra", "calculus", "matrix", "determinant", "eigenvalue",
    "limit", "series", "polynomial", "quadratic", "cubic",
    "sin", "cos", "tan", "log", "sqrt", "root"
]

PYTHON_KEYWORDS = [
    "write code", "python code", "script", "function", "class",
    "debug", "fix this code", "implement", "algorithm",
    "sort", "search", "data structure", "array", "list",
    "file", "read csv", "pandas", "numpy"
]

COMBINED_KEYWORDS = [
    "plot", "graph", "visualize", "visualise", "chart",
    "draw", "show graph", "plot and solve", "solve and plot"
]


def route_query(query: str) -> str:
    """
    Decide what type of query this is.
    
    Strategy:
    1. First, check for keywords (instant, no LLM needed)
    2. If unclear, ask the LLM to classify it
    
    Returns one of: 'math', 'python', 'combined', 'general'
    """
    query_lower = query.lower()

    # --- Step 1: Keyword matching (fast path) ---

    # Check for combined keywords FIRST (e.g. "plot x^2" would also match math)
    has_combined = any(kw in query_lower for kw in COMBINED_KEYWORDS)
    has_math = any(kw in query_lower for kw in MATH_KEYWORDS)
    has_python = any(kw in query_lower for kw in PYTHON_KEYWORDS)

    if has_combined and has_math:
        return "combined"

    if has_math and not has_python:
        return "math"

    if has_python:
        return "python"
    
    # Check for Python learning queries
    has_learn = any(kw in query_lower for kw in LEARN_KEYWORDS)
    if has_learn and not has_math and not has_combined:
        return "python_learn"

    # --- Step 2: LLM classification (for ambiguous queries) ---
    # Only used if keywords didn't give us a clear answer
    return classify_query(query)