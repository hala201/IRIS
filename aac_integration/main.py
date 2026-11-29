import time

from simulation.classifier_simulator import simulate_predictions
from processing.prediction_processor import PredictionProcessor
from processing.command_mapper import map_gesture
from controllers.aac_controller import WindowsAACController


processor = PredictionProcessor()
controller = WindowsAACController()

print("Starting simulation in 5 seconds...")
time.sleep(5)

for prediction in simulate_predictions():
    print(f"[PREDICTION] {prediction.name}")

    gesture = processor.process(prediction)

    if gesture is not None:
        command = map_gesture(gesture)

        if command is not None:
            print(f">>> [COMMAND] {command.name}")
            controller.execute(command)

print("\nSimulation complete.")
