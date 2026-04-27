import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self):
        self.mp_hands = mp.tasks.vision.HandLandmarker
        self.BaseOptions = mp.tasks.BaseOptions
        self.HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        self.VisionRunningMode = mp.tasks.vision.RunningMode

        options = self.HandLandmarkerOptions(
            base_options=self.BaseOptions(model_asset_path="hand_landmarker.task"),
            running_mode=self.VisionRunningMode.IMAGE,
            num_hands=1
        )

        self.detector = self.mp_hands.create_from_options(options)

    def find_hands(self, img):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        result = self.detector.detect(mp_image)

        if result.hand_landmarks:
            for hand_landmarks in result.hand_landmarks:
                for lm in hand_landmarks:
                    h, w, _ = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    cv2.circle(img, (cx, cy), 5, (0, 255, 0), -1)

        self.result = result
        return img

    def get_fingers(self):
        fingers = []

        if not self.result.hand_landmarks:
            return []

        lm = self.result.hand_landmarks[0]

        # Thumb
        fingers.append(1 if lm[4].x > lm[3].x else 0)

        # Other fingers
        tips = [8, 12, 16, 20]
        for tip in tips:
            fingers.append(1 if lm[tip].y < lm[tip - 2].y else 0)

        return fingers