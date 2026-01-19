import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import random

# Function to generate noise pattern using Pillow
def generate_noise(width, height, noise_level=50):
    # Create a blank image with random noise
    noise = Image.new('L', (width, height))
    pixels = noise.load()

    for i in range(width):
        for j in range(height):
            pixels[i, j] = random.randint(0, noise_level)

    return noise

# Function to overlay noise on a frame
def add_noise_to_frame(frame, noise, opacity=0.5):
    # Convert frame to PIL Image
    frame_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    # Resize noise to match the frame size
    
    # Blend the noise with the frame
    frame_pil = Image.blend(frame_pil, noise.convert('RGB'), opacity)

    # Convert back to OpenCV format (BGR)
    noisy_frame = cv2.cvtColor(np.array(frame_pil), cv2.COLOR_RGB2BGR)
    return noisy_frame

# Start webcam capture
cap = cv2.VideoCapture(0)

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    if not ret:
        break

    # Generate noise
    noise = generate_noise(frame.shape[1], frame.shape[0], noise_level=100)

    # Add noise to the frame
    noisy_frame = add_noise_to_frame(frame, noise, opacity=0.7)

    # Show the noisy frame
    cv2.imshow('Noisy Video Feed', noisy_frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the capture and close all windows
cap.release()
cv2.destroyAllWindows()
