from enum import Enum


class Gesture(Enum):
    NEUTRAL = 0
    RIGHT = 1
    LEFT = 2
    BLINK = 3


class Command(Enum):
    NEXT = 0
    PREVIOUS = 1
    SELECT = 2
    