from PIL import ImageFont, Image, ImageDraw
from datetime import datetime, time

hour = datetime.now().strftime("%I %p").lstrip('0') if datetime.now().hour != 0 else datetime.now().strftime("%I %p")
night_number = 2
power = 75
font = ImageFont.truetype("LCD_Solid.ttf",50)
CamImg = Image.open("Cam_Map.png").convert("RGBA")

out = None
is_recording = False

import numpy
import cv2

def open_camera(index):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        print(f"Error: Could not open camera with index {index}")
        return None
    return cap

default_cam = 0
vid = open_camera(default_cam)
vid.set(3, 1080)
vid.set(4, 920)

blink_interval = 0.5
last_blink_time = datetime.now().timestamp()
show_dot = True

while True:
    ret, frame = vid.read()

    frame_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    overlay_resized = CamImg.resize((CamImg.width//4*3, CamImg.height//4*3))
    position = ((frame_pil.width//2)+(frame_pil.height//6),frame_pil.height-300)

    frame_with_overlay = frame_pil.convert("RGBA")
    # frame_with_overlay.paste(overlay_resized, position, overlay_resized)


    draw = ImageDraw.Draw(frame_with_overlay)
    shape = [(10,10),(frame_pil.width - 10, frame_pil.height - 10)]
    draw.rectangle(shape, outline="white",width=5)
    font = ImageFont.truetype("LCD_Solid.ttf",32)
    draw.text((frame_pil.width-90-font.size,font.size-10), f'{hour}',
               font=font, fill='white')
    draw.text(((frame_pil.width-font.size)*(2/10)+30,(frame_pil.height-font.size)*(9/10)-18), f'{power}',
              font=font, fill='white')
    font = ImageFont.truetype("LCD_Solid.ttf",18)
    draw.text((frame_pil.width-90-font.size,font.size+40), f'Night {night_number}',
               font=font, fill='white')
    draw.text(((frame_pil.width-font.size)*(1/10)-30,(frame_pil.height-font.size)*(9/10)-20), f'Power left:    %',
              font=font, fill='white')
    draw.text(((frame_pil.width-font.size)*(1/10)-30,(frame_pil.height-font.size)*(9/10)+10), 'Usage:',
              font=font, fill='white')
    for i in range(2):
        draw.rectangle(
            (
                ((frame_pil.width-font.size)*(1/10)-25) + 65 + i * 20,  # X start
                ((frame_pil.height-font.size)*(9/10)+10) - 4,           # Y start
                ((frame_pil.width-font.size)*(1/10)-25) + 80 + i * 20, # X end
                ((frame_pil.height-font.size)*(9/10)+10) + 22           # Y end
            ),
            fill='lime'
        )
    if is_recording:
        current_time = datetime.now().timestamp()
        if current_time - last_blink_time >= blink_interval:
            show_dot = not show_dot
            last_blink_time = current_time
        if show_dot:
            draw.ellipse((35, 35, 80, 80), fill = 'red')
    
    final_frame = cv2.cvtColor(numpy.array(frame_with_overlay), cv2.COLOR_RGBA2BGR)

    if is_recording and out is not None:
        out.write(final_frame)
    
    cv2.imshow('CameraMonitor',final_frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'): # Press R to start/stop recording
        if not is_recording:
            is_recording = True
            # Initialize VideoWriter for recording
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # Use 'mp4v' codec for .mp4
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            out = cv2.VideoWriter(f'{timestamp}_recording.mp4', fourcc, 20.0, (frame.shape[1], frame.shape[0]))
            print("Recording started.")
        else:
            is_recording = False
            # Release VideoWriter and save the video
            out.release()
            out = None
            print("Recording stopped and saved.")
    
    if ord('0') <= key <= ord('9'): # Press number keys to switch cameras
        new_vid = key - ord('0')

        if new_vid != default_cam:
            new_camera = open_camera(new_vid)
            if new_camera is not None:
                vid.release()
                vid = new_camera
                default_cam = new_vid
                vid.set(3, 1080)
                vid.set(4, 920)
                print(f"Switched to camera {new_vid}.")
            else:
                print(f"Camera {new_vid} not available.")

    if key == ord('q'): # Press Q to quit
        break

vid.release()
cv2.destroyAllWindows()
