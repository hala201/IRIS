# Gesture-to-Command / AAC Integration

Initial prototype for converting EOG classifier predictions into commands that can control existing AAC software.

For now, we're simulating classifier outputs and using the Windows On-Screen Keyboard (OSK) to demonstrate the integration.

## Code Flow

```mermaid
flowchart TD
    A["Classifier Simulator<br/>(Eventually replaced by the ML classifier)"]
    B["Prediction Processor (FSM)<br/>Confirms gestures and removes duplicates"]
    C["Command Mapper<br/>Maps gestures to commands"]
    D["AAC Controller<br/>Executes commands using pynput"]
    E["Windows On-Screen Keyboard"]

    A -->|"BLINK, LEFT, RIGHT, NEUTRAL"| B
    B -->|"Accepted gesture"| C
    C -->|"SELECT, NEXT, PREVIOUS"| D
    D -->|"Simulated keypress"| E
```

## Gesture Mapping

| Gesture | Command |
|---------|---------|
| Blink | SELECT |
| Rightward saccade | NEXT |
| Leftward saccade | PREVIOUS |
| Fixation | No action |

## Prediction Processing

To handle repeated predictions from overlapping windows:

- Two consecutive matching predictions confirm a gesture.
- The processor locks after accepting a gesture to prevent duplicate commands.
- Two consecutive neutral predictions release the lock.

These thresholds are preliminary and can be adjusted once we have actual classifier outputs.

## Running the Demo

Install dependencies:

```bash
pip install -r requirements.txt
```

- Open Windows OSK (`Win + Ctrl + O`).
- Enable scanning mode and configure Space Bar as the selection key.
- Open Notepad or another text editor.

Run:

```bash
python main.py
```

## Current Limitations / Next Steps

- Only SELECT is currently supported by the Windows OSK integration.
- Implement manual NEXT/PREVIOUS navigation instead of timer-based scanning.
- Explore cross-platform AAC integration.
- Test and optimize prediction processing using actual ML outputs.