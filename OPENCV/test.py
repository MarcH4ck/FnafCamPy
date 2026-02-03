import cv2
import numpy as np
import random
import time

def fnaf1_static(frame):
    h, w, _ = frame.shape

    # Grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Strong noise
    noise = np.random.normal(0, 45, (h, w)).astype(np.int16)
    static = np.clip(gray.astype(np.int16) + noise, 0, 255).astype(np.uint8)

    # Flicker brightness
    flicker = random.randint(-20, 20)
    static = cv2.convertScaleAbs(static, alpha=1.0, beta=flicker)

    # Thick scanlines
    for y in range(0, h, 3):
        static[y:y+1, :] = 0

    # Horizontal jitter
    shift = random.randint(-5, 5)
    static = np.roll(static, shift, axis=1)

    # Signal tear (rare)
    if random.random() < 0.03:
        tear_y = random.randint(0, h-10)
        static[tear_y:tear_y+10, :] = np.roll(
            static[tear_y:tear_y+10, :],
            random.randint(-30, 30),
            axis=1
        )

    return cv2.cvtColor(static, cv2.COLOR_GRAY2BGR)


cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Lower FPS like FNAF cameras
    time.sleep(0.06)

    frame = fnaf1_static(frame)
    if random.random() < 0.08: #0.08
        for _ in range(random.randint(2, 5)):
            cv2.imshow("FNAF 1 Camera", frame)
            cv2.waitKey(1)

    # cv2.imshow("FNAF 1 Camera", frame)

    if cv2.waitKey(1) & 0xFF == 27: # ESC
        break

cap.release()
cv2.destroyAllWindows()
