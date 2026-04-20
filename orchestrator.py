import os
import asyncio
import uuid
from engine.script_engine import ScriptEngine
from engine.audio_engine import AudioEngine
from engine.visual_engine import VisualEngine
from engine.video_engine import VideoEngine

class VideoOrchestrator:
    def __init__(self, gemini_api_key):
        self.script_engine = ScriptEngine(gemini_api_key)
        self.audio_engine = AudioEngine()
        self.visual_engine = VisualEngine()
        
    async def create_video(self, topic, genre, duration, orientation, task_id=None):
        if not task_id:
            task_id = str(uuid.uuid4())
            
        temp_dir = f"temp_{task_id}"
        os.makedirs(temp_dir, exist_ok=True)
        
        # 1. Generate Script
        print(f"[{task_id}] Generating script...")
        script = self.script_engine.generate_script(topic, genre, duration, orientation)
        
        # 2. Set dimensions
        width, height = (1080, 1920) if orientation == "portrait" else (1920, 1080)
        video_engine = VideoEngine(width, height)
        
        scenes = []
        for i, scene_data in enumerate(script['scenes']):
            print(f"[{task_id}] Processing scene {i+1}...")
            
            # Paths
            audio_path = os.path.join(temp_dir, f"audio_{i}.mp3")
            image_path = os.path.join(temp_dir, f"image_{i}.jpg")
            
            # Generate Audio
            await self.audio_engine.generate_audio(scene_data['text'], audio_path)
            
            # Generate Visual
            self.visual_engine.save_image(scene_data['image_prompt'], width, height, image_path)
            
            # Create Scene Clip
            scene_clip = video_engine.create_scene(image_path, audio_path, scene_data['text'])
            scenes.append(scene_clip)
            
        # 3. Assemble Final Video
        print(f"[{task_id}] Assembling final video...")
        output_filename = f"output_{task_id}.mp4"
        output_path = os.path.join("outputs", output_filename)
        os.makedirs("outputs", exist_ok=True)
        
        video_engine.assemble_video(scenes, output_path)
        
        print(f"[{task_id}] Video completed: {output_path}")
        return output_path

if __name__ == "__main__":
    pass
