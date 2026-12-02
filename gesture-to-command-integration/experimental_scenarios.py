
from simulator import Prediction


def build_predictions(sequence, interval=0.1):
    """Convert a gesture sequence into timestamped predictions."""

    return [
        Prediction(
            timestamp=round(i * interval, 3),
            gesture=gesture,
            confidence=confidence
        )
        for i, (gesture, confidence) in enumerate(sequence)
    ]


# Reusable simulated predictions
N = ("NEUTRAL", 0.98)
R = ("RIGHT", 0.95)
L = ("LEFT", 0.95)
B = ("BLINK", 0.95)

LOW = ("BLINK", 0.45)
U = ("UNKNOWN", 0.90)


SCENARIOS = {

    "normal_sequence": {
        "description": "Three separate intentional gestures",
        "sequence": (
            [N] * 2
            + [R] * 4
            + [N] * 2
            + [L] * 3
            + [N] * 2
            + [B] * 3
            + [N] * 2
        ),
        "expected": ["NEXT", "PREVIOUS", "SELECT"]
    },

    "sustained_gesture": {
        "description": "One gesture lasting beyond the cooldown",
        "sequence": (
            [N] * 2
            + [B] * 15
            + [N] * 3
        ),
        "expected": ["SELECT"]
    },

    "repeated_intentional_selection": {
        "description": "Two distinct intentional selection gestures",
        "sequence": (
            [N] * 2
            + [B] * 3
            + [N] * 6
            + [B] * 3
            + [N] * 2
        ),
        "expected": ["SELECT", "SELECT"]
    },

    "isolated_false_prediction": {
        "description": "One incorrect active prediction",
        "sequence": (
            [N] * 4
            + [R]
            + [N] * 4
        ),
        "expected": []
    },

    "low_confidence_predictions": {
        "description": "Multiple uncertain blink predictions",
        "sequence": (
            [N] * 2
            + [LOW] * 5
            + [N] * 2
        ),
        "expected": []
    },

    "rapid_gestures": {
        "description": "Two intentional gestures close together",
        "sequence": (
            [N] * 2
            + [R] * 2
            + [N] * 2
            + [B] * 2
            + [N] * 2
        ),
        "expected": ["NEXT", "SELECT"]
    },

    "intermittent_neutral_error": {
        "description": "One sustained gesture with an incorrect neutral prediction",
        "sequence": (
            [N] * 2
            + [B] * 5
            + [N]
            + [B] * 8
            + [N] * 3
        ),
        "expected": ["SELECT"]
    },

    "unknown_predictions": {
        "description": "Unsupported classifier outputs",
        "sequence": (
            [N] * 2
            + [U] * 6
            + [N] * 2
        ),
        "expected": []
    }
}
