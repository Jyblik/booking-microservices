import ssl
import smtplib
import logging

from django.conf import settings
from pathlib import Path
from django.core.mail import EmailMessage
from string import Formatter

#logger = logging.getLogger(__name__)
p = Path(__file__).resolve().parent / "templates" / "booking_email.txt"

def create_body(body):
    with open(p, "r", encoding="utf-8") as f:
        text = f.read()

        formatter = Formatter()
        required_fields = {
            field
            for _, field, _, _ in formatter.parse(text)
            if field is not None
        }

        missing_fields = required_fields - body.keys()
        
        if missing_fields:
            raise ValueError(f"Missing template fields: {missing_fields}")

        return text.format_map(body)

def create_email(sender, recipient, subject, body):
    message = EmailMessage(
        subject=subject,
        body=create_body(body),
        from_email=sender,
        to=[recipient],
    )
    
    return message

def send_email(message):
    if message is None:
        raise ValueError("Email message cannot be None")
    return message.send(fail_silently=False)