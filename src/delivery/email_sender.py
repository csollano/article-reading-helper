import os # For accessing environment variables
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage

load_dotenv() # Load environment variables from .env file
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

def send_article(article):
    subject = "Your Daily Reading"

    body = f"""
Source: {article['source']}

Title: {article['title']}

Link: {article['link']}
"""

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = EMAIL_ADDRESS
    msg.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)