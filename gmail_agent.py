# gmail_agent.py
import time
from playwright.sync_api import sync_playwright

# 👇 Use your cloned Gmail profile folder
CHROME_PROFILE = r"C:\Users\Acer\AppData\Local\Google\Chrome\User Data\Default"

def send_email_via_gmail(recipient, subject, body):
    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=CHROME_PROFILE,
            channel="chrome",       # ✅ tells Playwright to use the real Chrome
            headless=False,         # show browser
            slow_mo=60              # slow down to look human
        )
        page = browser.new_page()
        page.goto("https://mail.google.com/mail/u/0/#inbox")

        # Wait until Gmail inbox is visible (means you’re logged in)
        page.wait_for_selector('div[gh="cm"]', timeout=20000)

        # Compose
        page.click('div[gh="cm"]')
        time.sleep(1)

        # Fill To, Subject, Body
        page.fill('textarea[name="to"]', recipient)
        page.fill('input[name="subjectbox"]', subject)
        body_box = page.locator('div[aria-label="Message Body"]')
        body_box.click()
        for ch in body:
            body_box.type(ch, delay=25)

        confirm = input("Send this email now? (y/n): ").lower()
        if confirm == "y":
            page.click('div[aria-label*="Send"]')
            print("✅ Email sent.")
        else:
            print("❌ Cancelled.")

        time.sleep(2)
        browser.close()
