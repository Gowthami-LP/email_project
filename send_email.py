import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv


def main() -> None:
    load_dotenv()

    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    receiver_email = os.getenv("RECEIVER_EMAIL")

    if not all((sender_email, sender_password, receiver_email)):
        raise ValueError(
            "Email configuration is missing. Set SENDER_EMAIL, "
            "SENDER_PASSWORD, and RECEIVER_EMAIL in .env."
        )

    message = EmailMessage()
    message["Subject"] = "Python Automatic Email"
    message["From"] = sender_email
    message["To"] = receiver_email
    message.set_content(
        "Hello!\n\n"
        "This is an automatic email sent using Python.\n"
        "Thank you!"
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(sender_email, sender_password)
        smtp.send_message(message)

    print("Email sent successfully!")


if __name__ == "__main__":
    main()
