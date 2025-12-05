# ai_engine.py
from ollama import chat
import json, re

def generate_subject_and_body(prompt: str):
    prompt_text = f"""
You are a professional email assistant.
Write a short and concise one-paragraph email for the following instruction.
First line: Subject (clear and short)
Then one blank line, then the body.

Instruction: {prompt}

Format your response like this:
Subject: <short subject here>

Body:
<one paragraph email body>
"""

    response = chat(
        model="mistral:instruct",
        options={"temperature": 0.4, "num_predict": 400},
        messages=[{"role": "user", "content": prompt_text}],
    )

    text = response["message"]["content"].strip()

    try:
        json_text = re.search(r"\{.*\}", text, re.S).group()
        data = json.loads(json_text)
        subject = data.get("subject", "").strip()
        body = data.get("body", "").strip()
    except Exception:
        parts = text.split("\n", 1)
        subject = parts[0].strip()
        body = parts[1].strip() if len(parts) > 1 else ""
    return subject, body
