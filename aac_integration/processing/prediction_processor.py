from models.enums import Gesture


class PredictionProcessor:

    def __init__(self):
        self.previous_prediction = None
        self.count = 0
        self.locked = False
        self.neutral_count = 0

    def process(self, prediction: Gesture) -> Gesture | None:

        # Handle neutral predictions
        if prediction == Gesture.NEUTRAL:
            self.neutral_count += 1
            self.count = 0
            self.previous_prediction = None

            if self.neutral_count >= 2:
                self.locked = False

            return None

        self.neutral_count = 0

        # Ignore predictions if already locked
        if self.locked:
            return None

        # Count consecutive matching predictions
        if prediction == self.previous_prediction:
            self.count += 1
        else:
            self.count = 1
            self.previous_prediction = prediction

        # Accept the gesture and lock
        if self.count >= 2:
            self.locked = True
            return prediction

        return None

    