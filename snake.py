import cv2
import mediapipe as mp
import pyautogui
import math
import subprocess
import sys
import time
import webbrowser

GAME_URL = "https://www.google.com/fbx?fbx=snake_arcade"
is_macos = sys.platform == "darwin"

if is_macos:
    from AppKit import (
        NSApplication,
        NSApplicationActivationPolicyAccessory,
        NSMakePoint,
        NSScreen,
        NSWindowCollectionBehaviorFullScreenNone,
        NSWindowCollectionBehaviorMoveToActiveSpace,
    )

    # Place les deux fenêtres dans la zone utile de l'écran principal.
    screen = NSScreen.mainScreen()
    area = screen.visibleFrame()
    left = round(area.origin.x)
    top = round(screen.frame().size.height - area.origin.y - area.size.height)
    width = round(area.size.width)
    height = round(area.size.height)
    game_width = round(width * 0.64)
    camera_width = round(width * 0.34)

    # Active Safari avant de créer la fenêtre caméra, dans le même espace macOS.
    subprocess.run(
        [
            "osascript", "-e",
            f'''tell application "Safari"
                make new document with properties {{URL:"{GAME_URL}"}}
                set bounds of front window to {{{left}, {top}, {left + game_width}, {top + height}}}
                activate
            end tell''',
        ],
        check=True,
    )
else:
    webbrowser.open(GAME_URL)

time.sleep(1)

# Setup MediaPipe Hands
hands = mp.solutions.hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
time.sleep(1)  # laisse macOS initialiser la caméra

prev_distance = None
camera_visible = False

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Impossible de lire la frame")
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]  # ✅ utilisé 'hand' au lieu de 'hand_landmarks'

        # Coordonnées base et tip de l'index
        base = hand.landmark[5]   # ✅ remplacé hand_landmarks par hand
        tip = hand.landmark[8]    # ✅ pareil ici

        # Calcul de l'angle
        dx = tip.x - base.x
        dy = tip.y - base.y
        angle = math.degrees(math.atan2(dy, dx))
        if angle < 0:
            angle += 360  # ✅ normalisation à [0,360]

        # Direction du snake
        if angle is not None:
            if angle < 45 or angle >= 315:
                pyautogui.press('right')
                print("> right")
            elif 45 <= angle < 135:
                pyautogui.press('down')
                print("_ down")
            elif 135 <= angle < 225:
                pyautogui.press('left')
                print("<left")
            elif 225 <= angle < 315:
                pyautogui.press('up')
                print("^ up")
            #time.sleep(0.2)  # ✅ pause pour éviter spam touches

        # Dessine la ligne entre base et tip
        x1, y1 = int(base.x * w), int(base.y * h)
        x2, y2 = int(tip.x * w), int(tip.y * h)
        cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)  # ✅ ajouté pour debug visuel

    if is_macos and not camera_visible:
        app = NSApplication.sharedApplication()
        app.setActivationPolicy_(NSApplicationActivationPolicyAccessory)
        cv2.namedWindow("Camera", cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)

    cv2.imshow("Camera", frame)
    if is_macos and not camera_visible:
        cv2.resizeWindow("Camera", camera_width, round(camera_width * 9 / 16))
        for window in app.windows():
            if window.title() == "Camera":
                window.setCollectionBehavior_(
                    NSWindowCollectionBehaviorMoveToActiveSpace
                    | NSWindowCollectionBehaviorFullScreenNone
                )
                window.setFrameTopLeftPoint_(NSMakePoint(
                    left + width - camera_width,
                    area.origin.y + area.size.height - 8,
                ))
                window.orderFrontRegardless()
                break
        camera_visible = True
    if cv2.waitKey(5) & 0xFF == 27:  # ESC pour quitter
        break

cap.release()
cv2.destroyAllWindows()
