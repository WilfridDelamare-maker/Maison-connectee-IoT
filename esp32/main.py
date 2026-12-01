print("Hello, ESP32!")

from machine import Pin #type: ignore
from time import sleep
import dht #type: ignore

sensor = dht.DHT22(Pin(15))
led = Pin(23, Pin.OUT)

while True:
    sensor.measure()

    temperature = sensor.temperature()
    humidity = sensor.humidity()

    print(f"Temperature: {temperature} °C")
    print(f"Humidity: {humidity} %")

    led.value(temperature > 25)

    sleep(2)
    