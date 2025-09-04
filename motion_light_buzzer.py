import RPi.GPIO as GPIO
import time

# Pin setup
PIR_PIN = 4
LED_PIN = 17
BUZZER_PIN = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

print("System with PIR, LED, and Buzzer running...")

try:
    while True:
        if GPIO.input(PIR_PIN):
            print("Motion detected!")
            GPIO.output(LED_PIN, True)   # Turn LED on
            GPIO.output(BUZZER_PIN, True) # Turn buzzer on
            time.sleep(2)
        else:
            GPIO.output(LED_PIN, False)
            GPIO.output(BUZZER_PIN, False)
        time.sleep(0.5)

except KeyboardInterrupt:
    print("Exiting...")
    GPIO.cleanup()
