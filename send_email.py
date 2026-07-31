import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = "abinaya12.tech@gmail.com"
APP_PASSWORD = "haet nwui fovv jhgv"
RECEIVER_EMAIL = "abinaya12.tech@gmail.com"


def send_backup_email(subject, body):

    try:

        message = MIMEMultipart()

        message["From"] = SENDER_EMAIL
        message["To"] = RECEIVER_EMAIL
        message["Subject"] = subject

        message.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(SENDER_EMAIL, APP_PASSWORD)

        server.send_message(message)

        server.quit()

        print("Email sent successfully!")

    except Exception as e:

        print("Email sending failed!")

        print(e)


if __name__ == "__main__":

    subject = "Linux Disaster Recovery - Test Email"

    body = """
Hello!

This is a test email from your Linux Disaster Recovery Project.

If you received this email,
your email notification module is working successfully.

Regards,
Linux Disaster Recovery Dashboard
"""

    send_backup_email(subject, body)
