import cv2
import numpy as np

cap = cv2.VideoCapture(0)

ret, prev = cap.read()
prev_gray = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # --- MOTION LAYER ---
    diff = cv2.absdiff(gray, prev_gray)
    _, mask = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)

    # Blur mask for smoother blending (very TD-like)
    mask = cv2.GaussianBlur(mask, (15, 15), 0)

    # Convert mask to alpha channel (0–1)
    alpha = mask.astype(float) / 255.0
    alpha = cv2.merge([alpha, alpha, alpha])

    # --- GLITCH LAYER ---
    glitch = cv2.applyColorMap(diff, cv2.COLORMAP_JET)

    # --- COMPOSITE (Over) ---
    output = (frame * (1 - alpha) + glitch * alpha).astype(np.uint8)

    cv2.imshow("Composite Output", output)

    prev_gray = gray
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
