
import csv
from pathlib import Path
from collections import Counter

from command_processor import CommandProcessor
from experimental_scenarios import (
    SCENARIOS,
    build_predictions
)


MODES = [
    "baseline",
    "temporal",
    "state_machine"
]


def evaluate_commands(expected, generated):
    """Compare intended and generated commands."""

    expected_counts = Counter(expected)
    generated_counts = Counter(generated)

    matched = sum(
        (expected_counts & generated_counts).values()
    )

    extra = sum(
        (generated_counts - expected_counts).values()
    )

    missed = sum(
        (expected_counts - generated_counts).values()
    )

    precision = (
        matched / len(generated)
        if generated else None
    )

    recall = (
        matched / len(expected)
        if expected else None
    )

    return {
        "matched_commands": matched,
        "extra_commands": extra,
        "missed_commands": missed,
        "precision": precision,
        "recall": recall,
        "exact_match": expected == generated
    }


def main():

    summary = []
    detailed_logs = []

    for scenario_name, scenario in SCENARIOS.items():

        print("\n" + "=" * 65)
        print(f"SCENARIO: {scenario_name.upper()}")
        print(scenario["description"])
        print(f"Expected: {scenario['expected']}")
        print("=" * 65)

        predictions = build_predictions(
            scenario["sequence"]
        )

        for mode in MODES:

            processor = CommandProcessor(mode=mode)

            generated = []

            for prediction in predictions:

                result = processor.process(prediction)

                if result.command is not None:
                    generated.append(result.command)

                detailed_logs.append({
                    "scenario": scenario_name,
                    "strategy": mode,
                    "timestamp": result.timestamp,
                    "gesture": result.gesture,
                    "confidence": result.confidence,
                    "command": result.command or "",
                    "reason": result.reason
                })

            metrics = evaluate_commands(
                scenario["expected"],
                generated
            )

            summary.append({
                "scenario": scenario_name,
                "strategy": mode,
                "expected_count": len(scenario["expected"]),
                "generated_count": len(generated),
                "expected_sequence": str(scenario["expected"]),
                "generated_sequence": str(generated),
                **metrics
            })

            status = (
                "PASS"
                if metrics["exact_match"]
                else "FAIL"
            )

            print(f"\nStrategy: {mode}")
            print(f"Generated: {generated}")
            print(
                f"Extra commands: "
                f"{metrics['extra_commands']}"
            )
            print(
                f"Missed commands: "
                f"{metrics['missed_commands']}"
            )
            print(f"Result: {status}")

    print("\n" + "=" * 65)
    print("OVERALL PERFORMANCE")
    print("=" * 65)

    for mode in MODES:

        rows = [
            row for row in summary
            if row["strategy"] == mode
        ]

        passed = sum(
            row["exact_match"] for row in rows
        )

        extra = sum(
            row["extra_commands"] for row in rows
        )

        missed = sum(
            row["missed_commands"] for row in rows
        )

        print(f"\n{mode.upper()}")
        print(f"Scenarios passed: {passed}/{len(rows)}")
        print(f"Total extra commands: {extra}")
        print(f"Total missed commands: {missed}")

    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    files = {
        "experimental_summary.csv": summary,
        "experimental_detailed_logs.csv": detailed_logs
    }

    for filename, rows in files.items():

        path = output_dir / filename

        with path.open(
            "w", newline="", encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=rows[0].keys()
            )

            writer.writeheader()
            writer.writerows(rows)

        print(f"\nSaved: {path}")


if __name__ == "__main__":
    main()
