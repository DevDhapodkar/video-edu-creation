import os
import asyncio
import uuid
import requests
from engine.script_engine import ScriptEngine
from engine.audio_engine import AudioEngine
from engine.visual_engine import VisualEngine
from engine.video_engine import VideoEngine

class VideoOrchestrator:
    def __init__(self, gemini_api_key):
        self.script_engine = ScriptEngine(gemini_api_key)
        self.audio_engine = AudioEngine()
        self.visual_engine = VisualEngine()
        
    async def create_video(self, topic, genre, duration, orientation, task_id=None, update_progress=None):
        if not task_id:
            task_id = str(uuid.uuid4())
            
        temp_dir = f"temp_{task_id}"
        os.makedirs(temp_dir, exist_ok=True)
        
        # 1. Fetch Teacher Character (DiceBear - 100% Reliable & Free)
        if update_progress: update_progress("Creating your AI teacher...")
        char_path = os.path.join(temp_dir, "teacher.png")
        try:
            char_url = "https://api.dicebear.com/7.x/avataaars/png?seed=AetherTeacher&backgroundColor=transparent&style=circle"
            response = requests.get(char_url)
            with open(char_path, "wb") as f:
                f.write(response.content)
        except:
            print("Failed to fetch character, will use slides only.")
            char_path = None

        # 2. Generate Script
        if update_progress: update_progress("Writing script...")
        print(f"[{task_id}] Generating script...")
        script = self.script_engine.generate_script(topic, genre, duration, orientation)
        
        # 2. Set dimensions
        width, height = (1080, 1920) if orientation == "portrait" else (1920, 1080)
        video_engine = VideoEngine(width, height)
        
        total_scenes = len(script['scenes'])
        
        # Concurrency limit (Max 2 scenes at a time for maximum stability)
        semaphore = asyncio.Semaphore(2)
        
        async def process_scene(i, scene_data):
            async with semaphore:
                # Stagger requests slightly
                await asyncio.sleep(i * 0.2)
                
                progress_msg = f"Generating scene {i+1}..."
                if update_progress: update_progress(progress_msg)
                print(f"[{task_id}] {progress_msg}")
                
                # Paths
                audio_path = os.path.join(temp_dir, f"audio_{i}.mp3")
                image_path = os.path.join(temp_dir, f"image_{i}.jpg")
                
                # Generate Audio and Slide in parallel
                await asyncio.gather(
                    self.audio_engine.generate_audio(scene_data['text'], audio_path),
                    asyncio.to_thread(self.visual_engine.save_slide, 
                                      scene_data.get('slide_title', 'Key Concept'), 
                                      scene_data.get('bullet_points', []), 
                                      scene_data.get('mood', 'Deep Space'),
                                      width, height, image_path,
                                      character_path=char_path)
                )
                
                # Create Scene Clip
                return video_engine.create_scene(image_path, audio_path, scene_data['text'])

        # Process all scenes in parallel
        scene_tasks = [process_scene(i, scene_data) for i, scene_data in enumerate(script['scenes'])]
        scenes = await asyncio.gather(*scene_tasks)
            
        # 3. Assemble Final Video
        if update_progress: update_progress("Rendering final video...")
        print(f"[{task_id}] Assembling final video...")
        output_filename = f"output_{task_id}.mp4"
        output_path = os.path.join("outputs", output_filename)
        os.makedirs("outputs", exist_ok=True)
        
        video_engine.assemble_video(scenes, output_path)
        
        print(f"[{task_id}] Video completed: {output_path}")
        return output_path

if __name__ == "__main__":
    pass
