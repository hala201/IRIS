
from simulator import simulate_predictions
from command_processor import CommandProcessor


modes = [
    "baseline",
    "temporal",
    "state_machine"
]


for mode in modes:

    print("\n" + "=" * 65)
    print(f"PROCESSING STRATEGY: {mode.upper()}")
    print("=" * 65)

    processor = CommandProcessor(mode=mode)

    accepted_commands = []

    for prediction in simulate_predictions():

        result = processor.process(prediction)

        print(
            f"{result.timestamp:5.2f}s | "
            f"{result.gesture:8} | "
            f"{str(result.command or '-'):8} | "
            f"{result.reason}"
        )

        if result.command is not None:
            accepted_commands.append(result.command)

    print("\nSummary")
    print(f"Total commands: {len(accepted_commands)}")
    print(f"Command sequence: {accepted_commands}")
