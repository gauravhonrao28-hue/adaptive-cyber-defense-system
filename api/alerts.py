import os
import smtplib

from email.message import EmailMessage

EMAIL_USER = os.getenv(
    "EMAIL_USER"
)

EMAIL_PASSWORD = os.getenv(
    "EMAIL_PASSWORD"
)

def send_alert(

    subject,

    body,

    receiver

):

    try:

        msg = EmailMessage()

        msg["Subject"] = subject

        msg["From"] = EMAIL_USER

        msg["To"] = receiver

        msg.set_content(body)

        with smtplib.SMTP_SSL(

            "smtp.gmail.com",

            465

        ) as smtp:

            smtp.login(

                EMAIL_USER,

                EMAIL_PASSWORD

            )

            smtp.send_message(msg)

    except Exception as e:

        print(e)