import requests
import json

# The address where Ollama runs on your Mac
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"

# The model we'll use by default
DEFAULT_MODEL = "deepseek-r1:7b"
FALLBACK_MODEL = "llama3.2:3b"


def generate_response(prompt: str, system: str = None, model: str = None) -> str:
    """
    Send a prompt to Ollama and get a response back.
    
    prompt  - the question or instruction
    system  - optional background instruction (e.g. "You are a math tutor")
    model   - which model to use (defaults to deepseek-r1:7b)
    """
    if model is None:
        model = DEFAULT_MODEL

    # Build the message list
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    payload = {
        "model": model,
        "messages": messages,
        "stream": False  # Wait for the full response before returning
    }

    try:
        response = requests.post(
            OLLAMA_CHAT_URL,
            json=payload,
            timeout=120  # Wait up to 2 minutes
        )
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"]

    except requests.exceptions.ConnectionError:
        return (
            "❌ ERROR: Cannot connect to Ollama. "
            "Please run 'ollama serve' in your terminal and try again."
        )
    except requests.exceptions.Timeout:
        return "❌ ERROR: The model took too long to respond. Try a shorter question."
    except Exception as e:
        return f"❌ ERROR: Something went wrong — {str(e)}"


def classify_query(query: str) -> str:
    """
    Ask the LLM to classify what type of query this is.
    Returns one of: 'math', 'python', 'combined', 'general'
    """
    system_prompt = """You are a query classifier. 
Respond with ONLY one word — no explanation, no punctuation.
Choose from exactly these options:
- math     (equations, derivatives, integrals, algebra, calculus, geometry)
- python   (write code, debug code, create a script, data analysis)
- combined (solve AND plot/visualize/graph)
- general  (everything else: questions, explanations, opinions, creative writing)"""

    prompt = f"Classify this query: {query}"

    result = generate_response(prompt, system=system_prompt)

    # Clean the response and validate it
    cleaned = result.strip().lower().split()[0] if result.strip() else "general"
    valid_types = {"math", "python", "combined", "general", "python_learn"}
    if cleaned in valid_types:
        return cleaned
    else:
        return "general"


def check_ollama_status() -> dict:
    """
    Check if Ollama is running and which models are available.
    Returns a dict with 'running' (bool) and 'models' (list).
    """
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        response.raise_for_status()
        data = response.json()
        models = [m["name"] for m in data.get("models", [])]
        return {"running": True, "models": models}
    except Exception:
        return {"running": False, "models": []}