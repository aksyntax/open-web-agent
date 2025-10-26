# main.py
from ai_engine import generate_subject_and_body
from gmail_agent import send_email_via_gmail

def main():
    print("=== Open Web Agent ===")
    recipient = input("Recipient email: ")
    user_prompt = input("What should the email be about?\n> ")

    print("\nGenerating email content from prompt...")
    subject, body = generate_subject_and_body(user_prompt)

    print("\n--- Preview ---")
    print(f"To: {recipient}")
    print(f"Subject: {subject}")
    print("\n" + body)
    print("----------------------")

    confirm = input("Open Gmail and fill automatically? (y/n): ").lower()
    if confirm == "y":
        send_email_via_gmail(recipient, subject, body)
    else:
        print("❌ Cancelled.")

if __name__ == "__main__":
    main()
