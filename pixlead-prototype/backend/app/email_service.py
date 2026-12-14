# Email Service Skeleton (AWS SES + SMTP ready)

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional

class EmailService:
    def __init__(self):
        # These will come from environment variables in production
        self.smtp_host = "email-smtp.us-east-1.amazonaws.com"  # AWS SES
        self.smtp_port = 587
        self.smtp_user = "YOUR_SES_SMTP_USERNAME"
        self.smtp_pass = "YOUR_SES_SMTP_PASSWORD"
        self.from_email = "marketing@pixarch.net"

    def send_email(self, to_email: str, subject: str, body: str, mailbox: Optional[str] = None) -> bool:
        """
        Send email via AWS SES or SMTP.
        In production, this will use the assigned marketing team member's mailbox.
        """
        try:
            msg = MIMEMultipart()
            msg["From"] = mailbox or self.from_email
            msg["To"] = to_email
            msg["Subject"] = subject

            msg.attach(MIMEText(body, "plain"))

            # Uncomment in production
            # with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
            #     server.starttls()
            #     server.login(self.smtp_user, self.smtp_pass)
            #     server.send_message(msg)

            print(f"[EMAIL SENT] To: {to_email} | Subject: {subject}")
            return True
        except Exception as e:
            print(f"[EMAIL ERROR] {e}")
            return False

email_service = EmailService()
