import cv2
import time
import pyautogui
from gesture_detector import HandDetector

cap = cv2.VideoCapture(0)
detector = HandDetector()

prev_action_time = 0
delay = 1  # seconds (to avoid multiple triggers)

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)  # mirror view
    img = detector.find_hands(img)

    fingers = detector.get_fingers()

    current_time = time.time()

    if fingers:
        total = sum(fingers)

        if current_time - prev_action_time > delay:

            if total == 0:
                cv2.putText(img, "FIST - PAUSE", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                pyautogui.press('space')
                prev_action_time = current_time

            elif total == 5:
                cv2.putText(img, "OPEN HAND - STOP", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

            elif total == 2:
                cv2.putText(img, "2 FINGERS - PLAY", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                pyautogui.press('space')
                prev_action_time = current_time

            elif fingers == [1, 0, 0, 0, 0]:
                cv2.putText(img, "THUMB - VOLUME UP", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
                pyautogui.press('volumeup')
                prev_action_time = current_time

    cv2.imshow("Gesture Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()