
from dataclasses import dataclass


@dataclass(frozen=True)
class Prediction:
    timestamp: float
    gesture: str
    confidence: float


def simulate_predictions():
    """
    Simulate classifier predictions generated from
    overlapping EOG signal windows.

    Predictions are generated at 100 ms intervals.
    Confidence scores are artificial test values.
    """

    sequence = [
        ("NEUTRAL", 0.98),
        ("NEUTRAL", 0.96),

        # One rightward eye movement
        ("RIGHT", 0.91),
        ("RIGHT", 0.94),
        ("RIGHT", 0.93),
        ("RIGHT", 0.90),

        ("NEUTRAL", 0.97),
        ("NEUTRAL", 0.98),

        # One leftward eye movement
        ("LEFT", 0.92),
        ("LEFT", 0.95),
        ("LEFT", 0.91),

        ("NEUTRAL", 0.97),
        ("NEUTRAL", 0.98),

        # One intentional blink
        ("BLINK", 0.95),
        ("BLINK", 0.97),
        ("BLINK", 0.94),

        ("NEUTRAL", 0.98),
        ("NEUTRAL", 0.97)
    ]

    for index, (gesture, confidence) in enumerate(sequence):
        yield Prediction(
            timestamp=round(index * 0.1, 3),
            gesture=gesture,
            confidence=confidence
        )


if __name__ == "__main__":
    for prediction in simulate_predictions():
        print(
            f"Time: {prediction.timestamp:.2f}s | "
            f"Gesture: {prediction.gesture:8} | "
            f"Confidence: {prediction.confidence:.2f}"
        )
