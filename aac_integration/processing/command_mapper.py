from models.enums import Gesture, Command


GESTURE_TO_COMMAND = {
    Gesture.RIGHT: Command.NEXT,
    Gesture.LEFT: Command.PREVIOUS,
    Gesture.BLINK: Command.SELECT,
}


def map_gesture(gesture: Gesture) -> Command | None:
    return GESTURE_TO_COMMAND.get(gesture)