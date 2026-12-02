# Gesture-to-Command Integration

## Overview

This project explores how simulated EOG classifier predictions can be translated into commands for an existing augmentative and alternative communication (AAC) application, AsTeRICS Grid.

The main objectives are to establish a practical gesture mapping, prevent repeated predictions of the same gesture from generating duplicate commands, and enable programmatic navigation and selection within the AAC interface.

## Gesture Mapping

| Gesture | Command | Keyboard Input |
|---|---|---|
| Right glance | NEXT | Right arrow |
| Left glance | PREVIOUS | Left arrow |
| Intentional blink | SELECT | Spacebar |
| Neutral / Unknown | No action | None |

## Implementation

- `simulator.py`: Generates simulated gesture predictions, timestamps and confidence scores.
- `gesture_mapping.py`: Defines gesture-to-command and command-to-key mappings.
- `command_processor.py`: Implements baseline, temporal filtering and state-machine processing.
- `aac_controller.py`: Sends keyboard events using PyAutoGUI.
- `main.py`: Connects the components and exports processing logs.
- `test_aac_control.py`: Tests programmatic AAC navigation and selection.
- `compare_strategies.py`: Performs an initial comparison of processing methods.
- `experimental_scenarios.py`: Defines eight simulated test scenarios.
- `evaluate_strategies.py`: Evaluates the three processing methods.
- `demo_message.py`: Enables interactive simulated gesture control.
- `results/`: Contains experimental summaries and detailed processing logs.

## Setup

Install the required dependency:

`pip install -r requirements.txt`

Open AsTeRICS Grid:

https://grid.asterics.eu/

Configure sequential input using the right arrow for NEXT, left arrow for PREVIOUS and spacebar for SELECT.

## Running the Prototype

**Simulation without AAC control:**

`python main.py`

**Live AAC integration:**

`python main.py --live`

**Evaluate processing methods:**

`python evaluate_strategies.py`

**Interactive demonstration:**

`python demo_message.py`

Interactive controls:

- R: Next element
- L: Previous element
- B: Select element
- Q: Exit

Ensure the AAC browser window is focused when keyboard events are transmitted.

## Experimental Results

Eight simulated scenarios were evaluated using three processing methods, resulting in 24 controlled software evaluations.

| Metric | Baseline | Temporal Filter | State Machine |
|---|---:|---:|---:|
| Generated commands | 54 | 12 | 8 |
| Extra commands | 45 | 4 | 0 |
| Missed commands | 0 | 1 | 1 |
| Exact sequence matches | 1/8 | 5/8 | 7/8 |
| Count-based precision | 16.7% | 66.7% | 100% |
| Count-based recall | 100% | 88.9% | 88.9% |

The state machine prevented all duplicate commands in the simulated tests but missed one rapid selection due to the cooldown period.

## Demonstration

[Watch the AAC integration demonstration](https://drive.google.com/file/d/1Ujd3kVs6sWopZByw4dITcDICn-SpftjK/view?usp=sharing)

## Limitations and Next Steps

- Connect and validate actual EOG classifier predictions.
- Distinguish intentional blinking from natural blinking.
- Optimize confidence thresholds, cooldown periods and neutral reset requirements.
- Improve application focus management.
- Evaluate complete communication tasks, including message completion time and navigation effort.

The current prototype uses simulated classifier outputs rather than actual EOG recordings. The command-processing logic and interaction with AsTeRICS Grid are functional.
