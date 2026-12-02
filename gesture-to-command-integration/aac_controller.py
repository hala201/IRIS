
from gesture_mapping import COMMAND_MAPPING


class AACController:

    def __init__(self, live=False, command_mapping=None):

        self.live = live

        self.mapping = dict(
            COMMAND_MAPPING
            if command_mapping is None
            else command_mapping
        )

        self.history = []
        self.keyboard = None

        if self.live:
            import pyautogui

            pyautogui.FAILSAFE = True
            pyautogui.PAUSE = 0.05

            self.keyboard = pyautogui

    def execute(self, command):

        if command not in self.mapping:
            raise ValueError(
                f"Unsupported AAC command: {command}"
            )

        key = self.mapping[command]

        if self.live:
            self.keyboard.press(key)
            status = "KEY_SENT"
        else:
            status = "SIMULATED"

        record = {
            "command": command,
            "key": key,
            "status": status
        }

        self.history.append(record)

        print(
            f"[AAC] {command} -> {key} | {status}"
        )

        return record
