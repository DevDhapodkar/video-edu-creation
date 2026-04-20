from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import uuid
from orchestrator import VideoOrchestrator
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Aether Video Studio")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    topic: str
    genre: str = "educational"
    duration: int = 30
    orientation: str = "portrait"

# In-memory task tracking (for simplicity)
tasks = {}

orchestrator = VideoOrchestrator(os.getenv("GEMINI_API_KEY"))

@app.post("/generate")
async def generate_video(request: VideoRequest, background_tasks: BackgroundTasks):
    print(f"Received request for topic: {request.topic}")
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "processing", "progress": 0}
    
    async def process():
        try:
            def update_task_progress(msg):
                tasks[task_id]["progress_msg"] = msg

            output_path = await orchestrator.create_video(
                request.topic, 
                request.genre, 
                request.duration, 
                request.orientation,
                task_id,
                update_task_progress
            )
            tasks[task_id] = {"status": "completed", "path": output_path}
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"Error processing video: {e}")
            tasks[task_id] = {"status": "failed", "error": str(e)}

    background_tasks.add_task(process)
    return {"task_id": task_id}

@app.get("/status/{task_id}")
async def get_status(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]

@app.get("/download/{task_id}")
async def download_video(task_id: str):
    if task_id not in tasks or tasks[task_id]["status"] != "completed":
        raise HTTPException(status_code=404, detail="Video not ready or not found")
    
    return FileResponse(tasks[task_id]["path"], media_type="video/mp4", filename=f"video_{task_id}.mp4")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
