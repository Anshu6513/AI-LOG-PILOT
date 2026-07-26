import ollama

MODEL = "llama3:latest"


def explain_log(log_message: str, root_cause: str):

    prompt = f"""
You are an experienced Site Reliability Engineer.

Log:
{log_message}

Predicted Root Cause:
{root_cause}

Respond in this exact format:

Root Cause:
...

Explanation:
...

Solution:
- ...
- ...
- ...

Prevention:
- ...
- ...
- ...
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]