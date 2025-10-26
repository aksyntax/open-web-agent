# ai_engine.py
from ollama import chat

def generate_subject_and_body(prompt: str):
    """Generate a subject and email body from a natural-language prompt."""
    prompt_text = f"""
You are an intelligent email assistant.
From the user's instruction below, first create a short and professional subject line,
then write a complete, polite email body that matches that subject.

User instruction: {prompt}

Respond ONLY in this JSON format:
{{
  "subject": "<subject line>",
  "body": "<email body>"
}}
"""

    response = chat(
        model="mistral:instruct",
        options={"temperature": 0.4, "num_predict": 400},
        messages=[{"role": "user", "content": prompt_text}],
    )

    text = response["message"]["content"].strip()

    # Simple extraction (because model outputs JSON text)
    import json, re
    try:
        # extract JSON block if extra text appears
        json_text = re.search(r"\{.*\}", text, re.S).group()
        data = json.loads(json_text)
        subject = data.get("subject", "").strip()
        body = data.get("body", "").strip()
    except Exception:
        # fallback: treat first line as subject, rest as body
        parts = text.split("\n", 1)
        subject = parts[0].strip()
        body = parts[1].strip() if len(parts) > 1 else ""
    return subject, body
