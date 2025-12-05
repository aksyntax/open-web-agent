# send_mail_background.py
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_real_email(sender, app_password, recipient, subject, body):
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(os.getenv("SMTP_SERVER"), 587) as server:
            server.starttls()
            server.login(sender, app_password)
            server.send_message(msg)
        print("✅ Email sent successfully via SMTP.")
    except Exception as e:
        print("❌ Email send failed:", e)
        raise
