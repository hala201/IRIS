import time
from pynput.keyboard import Controller, Key

keyboard = Controller()

print("Simulating blink in 5 seconds...")
time.sleep(5)

keyboard.press(Key.space)
keyboard.release(Key.space)

print("Selection command sent.")
