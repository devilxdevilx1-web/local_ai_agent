from knowledge.knowledge_search import search_knowledge, list_all_topics
from router import route_query
from engines.math_engine import solve_math
from engines.python_engine import run_code, extract_code
from engines.combined_engine import solve_and_plot
from memory.memory_manager import save_message, get_context_for_llm
from llm.local_llm import generate_response


def process_query(query: str, session_id: str = "default") -> dict:
    """
    The main function that handles every user message.
    
    Steps:
    1. Route the query (math / python / combined / general)
    2. Call the right engine
    3. Save the conversation to memory
    4. Return a structured response
    
    Returns a dict:
      - response (str)     — the text to show the user
      - engine_used (str)  — which engine handled it
      - plot_path (str)    — path to plot image, or None
      - success (bool)
      - steps (list)       — working steps, if any


    """

    # Step 1: Figure out what kind of query this is
    query_type = route_query(query)
    print(f"[controller] Query type: {query_type}")

    # Step 2: Load conversation history for context
    history = get_context_for_llm(session_id)

    # Step 3: Save the user's message
    save_message(session_id, "user", query)

    # Step 4: Call the right engine
    result = {
        "response": "",
        "engine_used": query_type,
        "plot_path": None,
        "success": True,
        "steps": []
    }

    if query_type == "math":
        math_result = solve_math(query)
        if math_result["success"]:
            result["response"] = math_result["result"]
            result["steps"] = math_result.get("steps", [])
        else:
            result["success"] = False
            result["response"] = f"I couldn't solve that: {math_result.get('error', 'Unknown error')}"

    elif query_type == "python_learn":
        # Search knowledge base first
        matches = search_knowledge(query)

        if matches:
            topic = matches[0]  # best match

            # Ask LLM to give a personalized explanation using our knowledge
            system = """You are an expert Python teacher. 
You have reference material about this topic. 
Use it to give a clear, friendly explanation with the example code provided.
Always show the code. Explain what each part does line by line if it's complex."""

            teach_prompt = f"""
Topic: {topic['topic']}
Difficulty: {topic['difficulty']}

Reference explanation:
{topic['explanation']}

Example code:
```python
{topic['code']}
```

The student asked: "{query}"

Teach this topic clearly. Run through the code example and explain what it does.
"""
            result["response"] = generate_response(teach_prompt, system=system)
            result["steps"] = [
                f"Topic found: {topic['topic']}",
                f"Difficulty: {topic['difficulty']}",
                f"Category: {topic['category']}"
            ]
            # Also run the example code so the student sees real output
            from engines.python_engine import run_code
            code_result = run_code(topic["code"])
            if code_result["success"] and code_result["output"]:
                result["response"] += f"\n\n**Live output:**\n```\n{code_result['output']}\n```"

        else:
            # Nothing in knowledge base — fall back to LLM
            result["response"] = generate_response(query, system="You are an expert Python teacher.")
            result["engine_used"] = "general"

    elif query_type == "python":
        # Ask the LLM to write code first
        system = "You are a Python expert. Write clean, working Python code. Always wrap code in ```python blocks."
        llm_response = generate_response(query, system=system)

        # Try to extract and run the code
        code = extract_code(llm_response)
        if code:
            run_result = run_code(code)
            if run_result["success"]:
                result["response"] = f"Here's the code I wrote:\n\n```python\n{code}\n```\n\n**Output:**\n```\n{run_result['output']}\n```"
            else:
                result["response"] = f"I wrote some code but it had an error:\n\n```python\n{code}\n```\n\n**Error:**\n```\n{run_result['error']}\n```"
                result["success"] = False
        else:
            result["response"] = llm_response

    elif query_type == "combined":
        combined_result = solve_and_plot(query)
        if combined_result["success"]:
            math_info = combined_result["math_result"]
            result["response"] = f"{math_info['result']}\n\nI've also generated a plot for you."
            result["steps"] = math_info.get("steps", [])
            result["plot_path"] = combined_result["plot_path"]
        else:
            result["success"] = False
            result["response"] = f"I ran into an issue: {combined_result.get('error', 'Unknown error')}"

    else:
        # General conversation — use LLM with full history context
        system = "You are a helpful, friendly AI assistant running locally on the user's Mac. Be clear and concise."
        
        # Build prompt with history for context
        if history:
            history_text = "\n".join([f"{m['role'].upper()}: {m['content']}" for m in history[-6:]])
            full_prompt = f"Previous conversation:\n{history_text}\n\nUser's new message: {query}"
        else:
            full_prompt = query

        result["response"] = generate_response(full_prompt, system=system)

    # Step 5: Save the assistant's response
    save_message(session_id, "assistant", result["response"])

    return result