from moviepy import AudioFileClip
import os

path = "/Users/devdhapodkar/Desktop/Desk/Sem VI/video creation/temp_327f8b9c-ed10-4968-8cde-ab8153f971e6/audio_4.mp3"
if os.path.exists(path):
    try:
        print(f"Loading {path}")
        audio = AudioFileClip(path)
        print(f"Duration: {audio.duration}")
        audio.close()
    except Exception as e:
        print(f"Error: {e}")
else:
    print("File not found")
