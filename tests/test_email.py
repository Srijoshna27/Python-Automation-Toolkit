from api_utils.email_sender import EmailSender

email = EmailSender()

result = email.send_email(
    sender_email="bangarisrijoshna928@gmail.com",
    sender_password="ovnqhbanhalgrtri",
    receiver_email="bangarisrijoshna928@gmail.com",
    subject="Automation Toolkit Test",
    body="Hello! Email automation works."
)

print(result)