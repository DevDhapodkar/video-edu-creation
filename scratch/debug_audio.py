
from moviepy import AudioFileClip
import os

audio_path = "/Users/devdhapodkar/Desktop/Desk/Sem VI/video creation/temp_327f8b9c-ed10-4968-8cde-ab8153f971e6/audio_4.mp3"
if os.path.exists(audio_path):
    print(f"File exists: {audio_path}")
    try:
        audio = AudioFileClip(audio_path)
        print(f"Duration: {audio.duration}")
    except Exception as e:
        print(f"Error: {e}")
else:
    print(f"File NOT found: {audio_path}")
