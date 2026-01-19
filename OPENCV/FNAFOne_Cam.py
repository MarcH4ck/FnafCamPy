from PIL import ImageFont, Image, ImageDraw
from datetime import datetime

hour = datetime.now().strftime("%I %p").lstrip('0') if datetime.now().hour != 0 else datetime.now().strftime("%I %p")
night_number = 4
font = ImageFont.truetype("LCD_Solid.ttf",50)
CamImg = Image.open("Cam_Map.png").convert("RGBA")

out = None
is_recording = False

import numpy
import cv2
vid = cv2.VideoCapture(0)
vid.set(3, 1080)
vid.set(4, 920)

while True:
    ret, frame = vid.read()

    frame_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    overlay_resized = CamImg.resize((CamImg.width//4*3, CamImg.height//4*3))
    position = ((frame_pil.width//2)+(frame_pil.height//6),frame_pil.height-300)

    frame_with_overlay = frame_pil.convert("RGBA")
    frame_with_overlay.paste(overlay_resized, position, overlay_resized)

    draw = ImageDraw.Draw(frame_with_overlay)
    shape = [(10,10),(frame_pil.width - 10, frame_pil.height - 10)]
    draw.rectangle(shape, outline="white",width=2)
    draw.ellipse((35, 35, 60, 60), fill = 'red')
    font = ImageFont.truetype("LCD_Solid.ttf",32)
    draw.text((frame_pil.width-80-font.size,font.size-15), f'{hour}', font=font, fill=(255,255,255))
    font = ImageFont.truetype("LCD_Solid.ttf",18)
    draw.text((frame_pil.width-90-font.size,font.size+40), f'Night {night_number}', font=font, fill=(255,255,255))
    
    final_frame = cv2.cvtColor(numpy.array(frame_with_overlay), cv2.COLOR_RGBA2BGR)

    if is_recording and out is not None:
        out.write(final_frame)
    
    cv2.imshow('CameraMonitor',final_frame)
    if cv2.waitKey(1) == ord('r'):
        if not is_recording:
            is_recording = True
            # Initialize VideoWriter for recording
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # Use 'mp4v' codec for .mp4
            out = cv2.VideoWriter('recording.mp4', fourcc, 20.0, (frame.shape[1], frame.shape[0]))
            print("Recording started.")
        else:
            is_recording = False
            # Release VideoWriter and save the video
            out.release()
            out = None
            print("Recording stopped and saved.")

    if cv2.waitKey(1) == 13: # ENTER
        break

vid.release()
cv2.destroyAllWindows()