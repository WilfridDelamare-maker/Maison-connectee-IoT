print("Hello, ESP32!")

from machine import Pin #type: ignore
from time import sleep

led = Pin(23, Pin.OUT)

while True:
    led.value(1)
    sleep(2)
    led.value(0)
    sleep(0.5)