from moviepy import (
    ImageClip, AudioFileClip, VideoFileClip, TextClip, CompositeVideoClip, concatenate_videoclips, ColorClip, vfx, VideoClip
)
import os
from engine.canvas_engine import CanvasEngine

class VideoEngine:
    def __init__(self, width=1080, height=1920):
        self.width = width
        self.height = height
        self.canvas = CanvasEngine(width, height)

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
            
        # Draw text with better typography
        try:
            font_path = "/System/Library/Fonts/Supplemental/Futura.ttc"
            font_size = 45 # Slightly smaller to avoid overflow
            font = ImageFont.truetype(font_path, font_size)
        except:
            font = ImageFont.load_default()
            
        def wrap_text(text, font, max_width):
            lines = []
            words = text.split()
            while words:
                line = ''
                while words and draw.textbbox((0, 0), line + words[0], font=font)[2] < max_width:
                    line += (words.pop(0) + ' ')
                if not line: # Single word too long
                    line = words.pop(0)
                lines.append(line.strip())
            return lines

        max_w = self.width * 0.85
        lines = wrap_text(text, font, max_w)
        
        # Calculate total height
        line_heights = [draw.textbbox((0, 0), l, font=font)[3] - draw.textbbox((0, 0), l, font=font)[1] for l in lines]
        total_h = sum(line_heights) + (len(lines) * 15)
        
        # Create a background box
        padding = 30
        box_y_start = 100 - total_h//2 - padding
        box_y_end = 100 + total_h//2 + padding
        
        # Draw rounded rectangle for premium feel
        draw.rounded_rectangle([self.width*0.05, box_y_start, self.width*0.95, box_y_end], radius=15, fill=(0, 0, 0, 200))
        
        # Draw lines
        current_y = 100 - total_h//2
        for line in lines:
            line_w = draw.textbbox((0, 0), line, font=font)[2]
            draw.text(((self.width - line_w) // 2, current_y), line, font=font, fill="white")
            current_y += (draw.textbbox((0, 0), line, font=font)[3] - draw.textbbox((0, 0), line, font=font)[1]) + 15
        
        # Convert PIL to MoviePy clip
        subtitle_img = np.array(img)
        return ImageClip(subtitle_img).with_duration(duration).with_position(('center', self.height * 0.78))

    def create_scene(self, scene_data, audio_path):
        print(f"  [VideoEngine] Loading audio: {os.path.basename(audio_path)}")
        audio = AudioFileClip(audio_path)
        duration = audio.duration
        
        # Procedural Frame-by-Frame Animation
        def make_frame(t):
            return self.canvas.get_frame(t, scene_data, duration)
            
        scene = VideoClip(make_frame, duration=duration).with_audio(audio)
        print(f"  [VideoEngine] Rendering procedural scene ({duration:.2f}s)")
        return scene

    def assemble_video(self, scenes, output_path):
        final_video = None
        try:
            print(f"[VideoEngine] Concatenating {len(scenes)} scenes with transitions...")
            # Add crossfade between scenes
            padding = 0.5
            video_clips = []
            for i, clip in enumerate(scenes):
                if i > 0:
                    clip = clip.with_start(video_clips[-1].end - padding).with_effects([vfx.CrossFadeIn(padding)])
                video_clips.append(clip)
            
            final_video = CompositeVideoClip(video_clips)
            
            print(f"[VideoEngine] Rendering high-quality video to {output_path}...")
            # Use yuv420p pixel format for maximum compatibility with QuickTime/Mac
            final_video.write_videofile(
                output_path, 
                fps=24, 
                codec="libx264", 
                audio_codec="aac", 
                temp_audiofile="temp-audio.m4a",
                remove_temp=True,
                threads=8,
                bitrate="5000k",
                preset="medium",
                ffmpeg_params=["-pix_fmt", "yuv420p"]
            )
            return output_path
        except Exception as e:
            print(f"[VideoEngine] Error during assembly: {e}")
            raise e
        finally:
            print("[VideoEngine] Cleaning up MoviePy resources...")
            if final_video:
                try:
                    final_video.close()
                except:
                    pass
            for scene in scenes:
                try:
                    scene.close()
                except:
                    pass

if __name__ == "__main__":
    pass
