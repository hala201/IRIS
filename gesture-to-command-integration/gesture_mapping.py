
# Mapping between predicted EOG gestures and AAC commands

GESTURE_MAPPING = {
    "LEFT": "PREVIOUS",
    "RIGHT": "NEXT",
    "BLINK": "SELECT",
    "NEUTRAL": None,
    "UNKNOWN": None
}

# Mapping between AAC commands and keyboard inputs

COMMAND_MAPPING = {
    "PREVIOUS": "left",
    "NEXT": "right",
    "SELECT": "space"
}
