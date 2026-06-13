import smtplib
from email.message import EmailMessage

class EmailSender:

    def send_email(
        self,
        sender_email,
        sender_password,
        receiver_email,
        subject,
        body
    ):

        try:

            msg = EmailMessage()

            msg["Subject"] = subject
            msg["From"] = sender_email
            msg["To"] = receiver_email

            msg.set_content(body)

            with smtplib.SMTP(
                "smtp.gmail.com",
                587
            ) as server:

                server.starttls()

                server.login(
                    sender_email,
                    sender_password
                )

                server.send_message(msg)

            return "Email Sent Successfully"

        except Exception as e:
            return f"Error: {e}"