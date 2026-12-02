import time

from simulator import Prediction
from command_processor import CommandProcessor
from aac_controller import AACController

processor = CommandProcessor(mode="state_machine")
controller = AACController(live=True)

gestures = {
    "r": "RIGHT",
    "l": "LEFT",
    "b": "BLINK"
}

timestamp = 0.0

print("IRIS - Interactive Communication Demo")
print("r = Next, l = Previous, b = Select, q = Quit")

while True:
    choice = input("\nEnter gesture: ").lower().strip()

    if choice == "q":
        break

    if choice not in gestures:
        print("Invalid gesture")
        continue

    print("Press Alt + Tab to switch to AAC.")

    for remaining in range(3, 0, -1):
        print(f"Sending gesture in {remaining}...")
        time.sleep(1)

    sequence = (
        [gestures[choice]] * 3
        + ["NEUTRAL"] * 6
    )

    for gesture in sequence:
        prediction = Prediction(timestamp, gesture, 0.95)
        result = processor.process(prediction)

        if result.command:
            controller.execute(result.command)

        timestamp += 0.1
        time.sleep(0.1)

    print("Gesture completed.")

print("Demo completed.")