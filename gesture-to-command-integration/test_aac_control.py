
import time
import pyautogui

pyautogui.FAILSAFE = True

print("IRIS - AAC Selection Test")
print("Select a letter using the arrow keys within 10 seconds.")

time.sleep(10)

print("Sending SELECT command")
pyautogui.press("space")

print("Selection test completed.")
