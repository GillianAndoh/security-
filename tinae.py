import smtplib
from email.mime.text import MIMEText

def send_email_alert():
    sender = "your_email@gmail.com"
    receiver = "receiver_email@gmail.com"
    password = "your_app_password"  # generate App Password in Gmail settings

    subject = "Security Alert!"
    body = "Motion detected in your smart home system!"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.sendmail(sender, receiver, msg.as_string())
        print("Email sent!")
    except Exception as e:
        print("Error sending email:", e)
