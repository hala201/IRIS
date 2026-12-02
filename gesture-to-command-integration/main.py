
import argparse
import csv
import time

from pathlib import Path

from simulator import simulate_predictions
from command_processor import CommandProcessor
from aac_controller import AACController


def main():

    parser = argparse.ArgumentParser(
        description="IRIS Gesture-to-AAC Integration"
    )

    parser.add_argument(
        "--live",
        action="store_true",
        help="Send keyboard events to the AAC application"
    )

    parser.add_argument(
        "--mode",
        choices=["baseline", "temporal", "state_machine"],
        default="state_machine"
    )

    args = parser.parse_args()

    processor = CommandProcessor(mode=args.mode)

    controller = AACController(live=args.live)

    predictions = list(simulate_predictions())

    logs = []

    print("\nIRIS - Gesture-to-AAC Integration")
    print(f"Processing strategy: {args.mode}")
    print(f"Live AAC control: {args.live}")

    if args.live:

        print("\nSwitch to AsTeRICS Grid.")
        print("The experiment starts in 5 seconds.")

        time.sleep(5)

    start_time = time.monotonic()

    for prediction in predictions:

        if args.live:

            target_time = (
                start_time + prediction.timestamp
            )

            remaining = target_time - time.monotonic()

            if remaining > 0:
                time.sleep(remaining)

        result = processor.process(prediction)

        print(
            f"{result.timestamp:.2f}s | "
            f"{result.gesture:8} | "
            f"{result.confidence:.2f} | "
            f"{result.reason}"
        )

        execution_status = "NO_COMMAND"
        key = ""

        if result.command is not None:

            record = controller.execute(result.command)

            execution_status = record["status"]
            key = record["key"]

        logs.append({
            "timestamp": result.timestamp,
            "gesture": result.gesture,
            "confidence": result.confidence,
            "command": result.command or "",
            "reason": result.reason,
            "key": key,
            "execution_status": execution_status
        })

    # Save experimental logs
    output_dir = Path("results")

    output_dir.mkdir(exist_ok=True)

    session_type = "live" if args.live else "simulation"

    output_file = output_dir / (
        f"{args.mode}_{session_type}_log.csv"
    )

    with output_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=logs[0].keys()
        )

        writer.writeheader()
        writer.writerows(logs)

    print("\n" + "=" * 50)
    print("EXPERIMENT SUMMARY")
    print("=" * 50)

    print(f"Predictions received: {len(predictions)}")

    print(
        f"Commands generated: {len(controller.history)}"
    )

    print("Command sequence:")

    for record in controller.history:
        print(f" - {record['command']}")

    print(f"\nLog saved to: {output_file}")


if __name__ == "__main__":
    main()
