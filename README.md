# Hand-Controlled Snake

Play Google Snake by pointing your index finger in front of your webcam. MediaPipe detects which way you’re pointing, and PyAutoGUI sends the corresponding arrow key. On macOS, the script places Safari and the camera side by side. On other platforms, it opens the game in your default browser.

## Installation

You’ll need **Python 3.11** and a webcam. On Windows and Linux, use 64-bit x86 Python. On Linux, use an X11 desktop session for keyboard input.

Open the project folder in VS Code and run these commands in its terminal.

### Windows

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe snake.py
```

### macOS and Linux

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python snake.py
```

To use VS Code’s Run button, use **Python: Select Interpreter** and choose the interpreter inside `.venv`.

## How to play

1. If macOS prompts you, allow camera access and permission to control Safari. To let the script send keystrokes, grant **Accessibility** permission to the app you use to run it, such as Terminal or PyCharm.
2. Click **Play** in the browser and keep the game focused. Point your index finger up, down, left, or right. The red line in the camera preview shows the detected direction.
3. To quit, select the **Camera** window and press **Esc**, or press **Ctrl+C** in the terminal.
