# Email Service - Pixarch SMTP

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
import os

class EmailService:
    def __init__(self):
        # Pixarch SMTP settings
        self.smtp_host = os.getenv("SMTP_HOST", "mail.pixarch.net")
        self.smtp_port = int(os.getenv("SMTP_PORT", "26"))
        self.smtp_user = os.getenv("SMTP_USER", "Zaynab@pixarch.net")
        self.smtp_pass = os.getenv("SMTP_PASS", "")  # Set via environment variable
        self.from_email = os.getenv("FROM_EMAIL", "Zaynab@pixarch.net")

    def send_email(self, to_email: str, subject: str, body: str, mailbox: Optional[str] = None) -> bool:
        """Send email via Pixarch SMTP"""
        if not self.smtp_pass:
            print("[EMAIL] SMTP password not set - simulating send")
            print(f"[EMAIL SIMULATED] To: {to_email} | Subject: {subject}")
            return True
            
        try:
            msg = MIMEMultipart()
            msg["From"] = mailbox or self.from_email
            msg["To"] = to_email
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))

            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_pass)
                server.send_message(msg)

            print(f"[EMAIL SENT] To: {to_email} | Subject: {subject}")
            return True
        except Exception as e:
            print(f"[EMAIL ERROR] {e}")
            return False

email_service = EmailService()
