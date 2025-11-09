import argparse
import smtplib
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

# ---------------- Configuration ----------------
GMX_EMAIL = os.environ['GMX_EMAIL']       # your GMX email
GMX_PASSWORD = os.environ['GMX_PASSWORD']         # GMX password or app-specific password
TO_EMAIL = os.environ['TO_EMAIL']         # fixed recipient
SUBJECT = 'EC2 Kindle Email'
BODY = 'Automated email sending news to your kindle'

SMTP_SERVER = 'mail.gmx.com'
SMTP_PORT = 465
# ------------------------------------------------

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Send an email via GMX with an attachment")
    parser.add_argument('attachment', type=str, help="Path to the file to attach")
    args = parser.parse_args()

    attachment_path = Path(args.attachment)
    if not attachment_path.is_file():
        print(f"Error: file {attachment_path} does not exist")
        return

    # Create the email
    msg = EmailMessage()
    msg['From'] = GMX_EMAIL
    msg['To'] = TO_EMAIL
    msg['Subject'] = SUBJECT
    msg.set_content(BODY)

    # Attach the file
    with open(attachment_path, 'rb') as f:
        data = f.read()
        msg.add_attachment(data,
                           maintype='application',
                           subtype='octet-stream',
                           filename=attachment_path.name)

    # Send the email
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.login(GMX_EMAIL, GMX_PASSWORD)
        smtp.send_message(msg)

    print(f"Email sent to {TO_EMAIL} with attachment {attachment_path.name}")


if __name__ == "__main__":
    main()
