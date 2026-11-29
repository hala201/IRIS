import time
from models.enums import Gesture

PREDICTION_INTERVAL = 0.25


def simulate_predictions():
    # Each tuple represents (blink count, neutral count)
    patterns = [
        (3, 4),
        (5, 3),
        (2, 6),
        (4, 2),
        (3, 5),
        (2, 3),
        (5, 4),
        (3, 2),
        (2, 6),
        (4, 3),
        (3, 2),
        (2, 4),
        (5, 6),
        (2, 3),
        (3, 5),
        (4, 2),
        (2, 4),
        (5, 3),
        (3, 6),
        (2, 2),
        (4, 5),
        (3, 3),
        (2, 4),
        (5, 2),
        (3, 6),
        (4, 3),
        (2, 5),
        (3, 2),
        (5, 4),
        (2, 3),
    ]

    predictions = [Gesture.NEUTRAL] * 4

    for blink_count, neutral_count in patterns:
        predictions.extend([Gesture.BLINK] * blink_count)
        predictions.extend([Gesture.NEUTRAL] * neutral_count)

    for prediction in predictions:
        yield prediction
        time.sleep(PREDICTION_INTERVAL)


if __name__ == "__main__":
    for prediction in simulate_predictions():
        print(prediction.name)