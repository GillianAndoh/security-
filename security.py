import RPi.GPIO as GPIO
import time
import smtplib
from email.mime.text import MIMEText

# GPIO pins
PIR_PIN = 4
LED_PIN = 17
BUZZER_PIN = 27

# Email setup
SENDER = "your_email@gmail.com"
RECEIVER = "receiver_email@gmail.com"
PASSWORD = "your_app_password"  # Gmail App Password

def send_email_alert():
    subject = "Security Alert!"
    body = "⚠️ Motion detected in your Smart Home Security System!"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER
    msg["To"] = RECEIVER

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER, PASSWORD)
            server.sendmail(SENDER, RECEIVER, msg.as_string())
        print("✅ Email sent!")
    except Exception as e:
        print("❌ Email failed:", e)

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

print("Security system running...")

try:
    while True:
        if GPIO.input(PIR_PIN):
            print("🚨 Motion detected!")
            GPIO.output(LED_PIN, True)
            GPIO.output(BUZZER_PIN, True)
            send_email_alert()
            time.sleep(5)  # wait before next alert
        else:
            GPIO.output(LED_PIN, False)
            GPIO.output(BUZZER_PIN, False)
        time.sleep(1)

except KeyboardInterrupt:
    print("Shutting down...")
    GPIO.cleanup()
