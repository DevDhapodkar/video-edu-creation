
from moviepy import ImageClip, AudioFileClip, CompositeVideoClip, vfx
import os
import numpy as np
from PIL import Image

temp_dir = "/Users/devdhapodkar/Desktop/Desk/Sem VI/video creation/temp_327f8b9c-ed10-4968-8cde-ab8153f971e6"
bg_path = os.path.join(temp_dir, "bg_4.jpg")
text_path = os.path.join(temp_dir, "text_4.png")
audio_path = os.path.join(temp_dir, "audio_4.mp3")
char_path = os.path.join(temp_dir, "teacher.png")

width, height = 1080, 1920

print("Loading audio...")
audio = AudioFileClip(audio_path)
duration = audio.duration
print(f"Duration: {duration}")

print("Loading background...")
bg = ImageClip(bg_path).with_duration(duration)
bg = bg.resized(height=height * 1.1).with_position('center')
print("Applying background resize lambda...")
bg = bg.resized(lambda t: 1 + 0.05 * (t / duration))

print("Loading text...")
text_img = Image.open(text_path).convert("RGBA")
text = ImageClip(np.array(text_img)).with_duration(duration)
text = text.with_start(0.5).with_effects([vfx.CrossFadeIn(0.5)])

print("Loading char...")
img_pil = Image.open(char_path).convert("RGBA")
char = ImageClip(np.array(img_pil)).with_duration(duration)
char_w = int(width * 0.45)
char = char.resized(width=char_w)

def char_pos(t):
    start_x = width
    end_x = width - char_w
    if t < 0.6:
        curr_x = start_x - (start_x - end_x) * (t / 0.6)
    else:
        curr_x = end_x
    return (curr_x, height - char.h)

char = char.resized(lambda t: 1.0 + (0.1 * (1 - t/0.6) if t < 0.6 else 0))
char = char.with_position(char_pos)

print("Compositing...")
layers = [bg, text, char]
scene = CompositeVideoClip(layers, size=(width, height)).with_audio(audio)
print("Scene created successfully!")
