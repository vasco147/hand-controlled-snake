<<<<<<< HEAD
# Hand-Controlled Snake

Play Google Snake by pointing your index finger in front of your webcam. MediaPipe detects which way you’re pointing, and PyAutoGUI sends the corresponding arrow key. The script opens the game in Safari on the left and the camera preview on the right.

## Installation

You’ll need **macOS**, **Safari**, **Python 3.11**, and a webcam. Run these commands from the project folder.

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python snake.py
```

## How to play

1. If macOS prompts you, allow camera access and permission to control Safari. To let the script send keystrokes, grant **Accessibility** permission to the app you use to run it, such as Terminal or PyCharm.
2. Click **Play** in Safari and point your index finger up, down, left, or right. The red line in the preview shows which direction the script detects.
3. To quit, select the **Camera** window and press **Esc**, or press **Ctrl+C** in the terminal.
=======

>>>>>>> origin/main
