# server.py
from fastapi import FastAPI
from pydantic import BaseModel
from ai_engine import generate_subject_and_body
from send_mail_background import send_real_email  # we'll create this next
import threading
import os

app = FastAPI() 

# Environment variables (set these on Railway)
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

class PromptRequest(BaseModel):
    recipient: str
    prompt: str

@app.get("/")
def home():
    return {"status": "Running", "message": "Open Web Agent is online."}

@app.post("/send-mail")
def send_mail(data: PromptRequest):
    recipient = data.recipient
    prompt = data.prompt

    # Generate subject & body
    subject, body = generate_subject_and_body(prompt)

    # Send in background
    thread = threading.Thread(
        target=send_real_email,
        args=(SENDER_EMAIL, APP_PASSWORD, recipient, subject, body),
    )
    thread.start()

    return {
        "status": "Success",
        "recipient": recipient,
        "subject": subject,
        "body": body,
    }
