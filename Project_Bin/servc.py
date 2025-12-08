# -*- coding: utf-8 -*-
import lgpio
import time

SERVO_PIN = 12      # GPIO12, Physical Pin 32
FREQ = 50           # Servo works at 50Hz

chip = lgpio.gpiochip_open(0)
lgpio.gpio_claim_output(chip, SERVO_PIN)

def set_duty(duty):
    lgpio.tx_pwm(chip, SERVO_PIN, FREQ, duty)

try:
    print("Moving servo: LEFT -> RIGHT -> LEFT")

    # Leftmost end (around 2.5% duty cycle)
    set_duty(2.5)
    time.sleep(2)

    # Rightmost end (around 12.5% duty cycle)
    set_duty(12.5)
    time.sleep(2)

    # Back to leftmost end
    set_duty(2.5)
    time.sleep(2)

finally:
    lgpio.gpio_write(chip, SERVO_PIN, 0)
    lgpio.gpiochip_close(chip)
    print("Sweep complete!")
