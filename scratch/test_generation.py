import asyncio
import os
from orchestrator import VideoOrchestrator
from dotenv import load_dotenv

load_dotenv()

async def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env")
        return
        
    orchestrator = VideoOrchestrator(api_key)
    
    topic = "The wonders of Quantum Computing"
    genre = "educational"
    duration = 30
    orientation = "portrait"
    
    print(f"Starting video creation for topic: {topic}")
    try:
        output_path = await orchestrator.create_video(
            topic, genre, duration, orientation,
            update_progress=lambda msg: print(f"Progress: {msg}")
        )
        print(f"Success! Video saved at: {output_path}")
    except Exception as e:
        print(f"Failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
