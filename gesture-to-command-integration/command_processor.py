
from dataclasses import dataclass
from typing import Optional

from gesture_mapping import GESTURE_MAPPING
from simulator import Prediction


@dataclass
class ProcessorConfig:
    confidence_threshold: float = 0.80
    confirmation_windows: int = 2
    cooldown_seconds: float = 0.5
    neutral_windows: int = 2


@dataclass
class CommandResult:
    timestamp: float
    gesture: str
    confidence: float
    command: Optional[str]
    reason: str


class CommandProcessor:

    def __init__(
        self,
        mode="state_machine",
        config=None,
        gesture_mapping=None
    ):
        valid_modes = {
            "baseline",
            "temporal",
            "state_machine"
        }

        if mode not in valid_modes:
            raise ValueError(f"Invalid processing mode: {mode}")

        self.mode = mode
        self.config = config or ProcessorConfig()
        self.mapping = dict(
            GESTURE_MAPPING
            if gesture_mapping is None
            else gesture_mapping
        )

        self.reset()

    def reset(self):
        """Reset the processor for a new session."""

        self.candidate = None
        self.candidate_count = 0
        self.neutral_count = 0
        self.last_command_time = float("-inf")
        self.locked = False

    def process(self, prediction: Prediction) -> CommandResult:

        gesture = prediction.gesture.upper()
        timestamp = prediction.timestamp
        confidence = prediction.confidence

        command = self.mapping.get(gesture)

        def result(command, reason):
            return CommandResult(
                timestamp=timestamp,
                gesture=gesture,
                confidence=confidence,
                command=command,
                reason=reason
            )

        # Strategy 1: Unfiltered baseline
        if self.mode == "baseline":
            if command is None:
                return result(None, "No mapped command")

            return result(command, "Command accepted")

        # Reject low-confidence predictions
        if confidence < self.config.confidence_threshold:
            self.candidate = None
            self.candidate_count = 0
            self.neutral_count = 0

            return result(None, "Low confidence")

        # Detect a return to the neutral state
        if gesture == "NEUTRAL":
            self.neutral_count += 1
            self.candidate = None
            self.candidate_count = 0

            if (
                self.neutral_count
                >= self.config.neutral_windows
            ):
                self.locked = False
                return result(None, "Neutral reset")

            return result(None, "Neutral detected")

        self.neutral_count = 0

        # Reject unsupported gestures
        if command is None:
            self.candidate = None
            self.candidate_count = 0

            return result(None, "Unsupported gesture")

        # State-machine duplicate prevention
        if self.mode == "state_machine" and self.locked:
            return result(None, "Awaiting neutral reset")

        # Track consecutive matching predictions
        if gesture == self.candidate:
            self.candidate_count += 1
        else:
            self.candidate = gesture
            self.candidate_count = 1

        # Require temporal confirmation
        if (
            self.candidate_count
            < self.config.confirmation_windows
        ):
            return result(None, "Awaiting confirmation")

        # Enforce minimum time between commands
        elapsed = timestamp - self.last_command_time

        if elapsed + 1e-9 < self.config.cooldown_seconds:
            return result(None, "Cooldown active")

        # Accept the command
        self.last_command_time = timestamp

        if self.mode == "state_machine":
            self.locked = True

        self.candidate = None
        self.candidate_count = 0

        return result(command, "Command accepted")
