from moviepy import (
    ImageClip, AudioFileClip, VideoFileClip, TextClip, CompositeVideoClip, concatenate_videoclips, ColorClip
)
import os

class VideoEngine:
    def __init__(self, width=1080, height=1920):
        self.width = width
        self.height = height

    def create_subtitle_clip(self, text, duration):
        from PIL import Image, ImageDraw, ImageFont
        import numpy as np
        
        # Create a transparent image for subtitles
        img = Image.new('RGBA', (self.width, 200), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw a semi-transparent background box
        # Try to use a default font
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 60)
        except:
            font = ImageFont.load_default()
            
        # Get text size
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        w, h = right - left, bottom - top
        
        # Draw background box
        padding = 20
        box_left = (self.width - w) // 2 - padding
        box_top = (200 - h) // 2 - padding
        box_right = (self.width + w) // 2 + padding
        box_bottom = (200 + h) // 2 + padding
        draw.rectangle([box_left, box_top, box_right, box_bottom], fill=(0, 0, 0, 160))
        
        # Draw text
        draw.text(((self.width - w) // 2, (200 - h) // 2), text, font=font, fill="white")
        
        # Convert PIL to MoviePy clip
        subtitle_img = np.array(img)
        return ImageClip(subtitle_img).with_duration(duration).with_position(('center', self.height * 0.8))

    def create_scene(self, image_path, audio_path, subtitle_text):
        audio = AudioFileClip(audio_path)
        duration = audio.duration
        
        # Image with Ken Burns (simple zoom)
        image = ImageClip(image_path).with_duration(duration).resized(height=self.height * 1.2)
        image = image.with_position('center')
        
        def zoom(t):
            return 1 + 0.1 * (t / duration)
        
        image = image.resized(zoom)

        # Subtitle using PIL fallback
        subtitle = self.create_subtitle_clip(subtitle_text, duration)

        return CompositeVideoClip([image, subtitle], size=(self.width, self.height)).with_audio(audio)

    def assemble_video(self, scenes, output_path):
        clips = []
        for scene in scenes:
            clips.append(scene)
        
        final_video = concatenate_videoclips(clips, method="compose")
        final_video.write_videofile(output_path, fps=24, codec="libx264", audio_codec="aac")
        return output_path

if __name__ == "__main__":
    pass
