from pynput.keyboard import Controller, Key
from models.enums import Command


class WindowsAACController:

    def __init__(self):
        self.keyboard = Controller()

    def execute(self, command: Command) -> None:
        match command:
            case Command.SELECT:
                self.keyboard.press(Key.space)
                self.keyboard.release(Key.space)

            case Command.NEXT | Command.PREVIOUS:
                # TODO : Impement this
                print("havent done yet oop")

                