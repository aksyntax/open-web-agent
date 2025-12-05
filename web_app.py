# # web_app.py
# from fastapi import FastAPI, Request, Form
# from fastapi.responses import HTMLResponse, JSONResponse
# from fastapi.templating import Jinja2Templates
# from fastapi.middleware.cors import CORSMiddleware
# from ai_engine import generate_subject_and_body
# from send_mail_background import send_real_email
# from dotenv import load_dotenv
# import os

# # Load credentials securely from .env
# load_dotenv()
# SENDER_EMAIL = os.getenv("SENDER_EMAIL")
# APP_PASSWORD = os.getenv("APP_PASSWORD")

# app = FastAPI()
# templates = Jinja2Templates(directory="templates")

# # Allow JS fetch from same origin
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):
#     return templates.TemplateResponse("index.html", {"request": request})

# @app.post("/api/generate")
# async def api_generate(prompt: str = Form(...)):
#     try:
#         subject, body = generate_subject_and_body(prompt)
#         return JSONResponse({"ok": True, "subject": subject, "body": body})
#     except Exception as e:
#         return JSONResponse({"ok": False, "error": str(e)}, status_code=500)

# @app.post("/api/send")
# async def api_send(recipient: str = Form(...), subject: str = Form(...), body: str = Form(...)):
#     try:
#         print(f"DEBUG: Using {SENDER_EMAIL}, password length {len(APP_PASSWORD or '')}")
#         send_real_email(SENDER_EMAIL, APP_PASSWORD, recipient, subject, body)
#         return JSONResponse({"ok": True, "message": " Email sent successfully!"})
#     except Exception as e:
#         print("Email send failed:", e)
#         return JSONResponse({"ok": False, "error": str(e)}, status_code=500)



# web_app.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from ai_engine import generate_subject_and_body
from send_mail_background import send_real_email
from dotenv import load_dotenv
import os, csv
from datetime import datetime

# Load Gmail credentials securely
load_dotenv()
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Allow local browser access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/generate")
async def api_generate(prompt: str = Form(...), tone: str = Form("Formal")):
    try:
        # Include tone in prompt for richer generation
        modified_prompt = f"Tone: {tone}. {prompt}"
        subject, body = generate_subject_and_body(modified_prompt)
        return JSONResponse({"ok": True, "subject": subject, "body": body})
    except Exception as e:
        return JSONResponse({"ok": False, "error": str(e)}, status_code=500)

@app.post("/api/send")
async def api_send(recipient: str = Form(...), subject: str = Form(...), body: str = Form(...)):
    try:
        send_real_email(SENDER_EMAIL, APP_PASSWORD, recipient, subject, body)
        log_sent_email(recipient, subject, body, "Sent ✅")
        return JSONResponse({"ok": True, "message": "✅ Email sent successfully!"})
    except Exception as e:
        log_sent_email(recipient, subject, body, f"Failed ❌ ({e})")
        return JSONResponse({"ok": False, "error": str(e)}, status_code=500)

def log_sent_email(recipient, subject, body, status):
    """Append sent mail details to CSV file."""
    with open("sent_emails.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), recipient, subject, body, status])
