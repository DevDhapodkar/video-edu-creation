import edge_tts
import asyncio
import os

class AudioEngine:
    def __init__(self, voice="en-US-GuyNeural"):
        self.voice = voice

    async def generate_audio(self, text, output_path):
        communicate = edge_tts.Communicate(text, self.voice)
        try:
            # Increase rate for more professional, energetic delivery
            # Using wait_for to ensure it doesn't hang
            await asyncio.wait_for(communicate.save(output_path), timeout=30)
            return output_path
        except Exception as e:
            print(f"Error generating audio: {e}")
            raise e

    async def add_bgm(self, vocal_path, bgm_url, output_path):
        # Professional BGM mixing
        # We'll use requests to fetch a cinematic loop if not provided
        import requests
        from moviepy import AudioFileClip, CompositeAudioClip, vfx
        
        try:
            # Cinematic Ambient Loop (royalty free fallback)
            bgm_path = "temp_bgm.mp3"
            if not os.path.exists(bgm_path):
                # Fetch a professional ambient loop
                url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" # Placeholder for professional loop
                r = requests.get(url, stream=True)
                with open(bgm_path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=1024): 
                        if chunk: f.write(chunk)
            
            vocal = AudioFileClip(vocal_path)
            bgm = AudioFileClip(bgm_path).with_duration(vocal.duration).with_effects([vfx.MultiplyVolume(0.15)]) # Low BGM
            
            # Fade in/out for professional feel
            bgm = bgm.with_effects([vfx.AudioFadeIn(1), vfx.AudioFadeOut(1)])
            
            final_audio = CompositeAudioClip([vocal, bgm])
            final_audio.write_audiofile(output_path, fps=44100, bitrate="192k")
            final_audio.close()
            vocal.close()
            bgm.close()
            return output_path
        except Exception as e:
            print(f"BGM mixing failed: {e}. Using original vocal.")
            import shutil
            shutil.copy(vocal_path, output_path)
            return output_path

if __name__ == "__main__":
    # Test
    # engine = AudioEngine()
    # asyncio.run(engine.generate_audio("Hello, this is a professional voiceover.", "test.mp3"))
    pass
