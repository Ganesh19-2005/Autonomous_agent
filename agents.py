import ollama

def planner_agent(user_input, language):
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": f"Create a step-by-step plan for: {user_input} in {language}"}
        ]
    )
    return response['message']['content']


def coder_agent(plan, language):
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": f"Write ONLY {language} code for this plan:\n{plan}"}
        ]
    )
    return response['message']['content']


def debugger_agent(code, error, language):
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"Fix this {language} code:\n{code}\n\nError:\n{error}\n\nReturn ONLY corrected code."
            }
        ]
    )
    return response['message']['content']


def explain_code(code):
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": f"Explain this code in simple terms:\n{code}"}
        ]
    )
    return response['message']['content']