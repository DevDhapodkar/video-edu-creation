import edge_tts
import asyncio
import os

class AudioEngine:
    def __init__(self, voice="en-US-AndrewNeural"):
        self.voice = voice

    async def generate_audio(self, text: str, output_path: str):
        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(output_path)
        return output_path

if __name__ == "__main__":
    # Test
    # engine = AudioEngine()
    # asyncio.run(engine.generate_audio("Hello, this is a professional voiceover.", "test.mp3"))
    pass
