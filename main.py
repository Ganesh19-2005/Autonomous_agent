from agents import planner_agent, coder_agent, debugger_agent, explain_code
from tools import run_code


def clean_code(code):
    code = code.replace("```", "")
    return code.strip()


def autonomous_agent(user_input, language):

    plan = planner_agent(user_input, language)
    code = coder_agent(plan, language)

    cleaned_code = clean_code(code)

    with open("generated_code.py", "w") as f:
        f.write(cleaned_code)

    for i in range(3):
        result = run_code()

        if result["success"]:
            explanation = explain_code(cleaned_code)
            return cleaned_code, result["output"], result["error"], explanation

        else:
            code = debugger_agent(cleaned_code, result["error"], language)
            cleaned_code = clean_code(code)

            with open("generated_code.py", "w") as f:
                f.write(cleaned_code)

    explanation = explain_code(cleaned_code)
    return cleaned_code, result["output"], result["error"], explanation