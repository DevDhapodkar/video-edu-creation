from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import uuid
from orchestrator import VideoOrchestrator
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Video Studio")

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
    tasks[task_id] = {
        "status": "pending",
        "progress_msg": "Queueing...",
        "logs": ["Initialized task..."]
    }
    
    async def process():
        def update_progress(msg):
            print(f"[{task_id}] PROGRESS: {msg}")
            tasks[task_id]["progress_msg"] = msg
            if "logs" not in tasks[task_id]: tasks[task_id]["logs"] = []
            tasks[task_id]["logs"].append(msg)
        
        try:
            result = await orchestrator.create_video(
                request.topic, 
                request.genre, 
                request.duration, 
                request.orientation,
                task_id,
                update_progress
            )
            tasks[task_id] = {
                "status": "completed", 
                "path": result["path"],
                "youtube_id": result["youtube_id"],
                "youtube_url": f"https://youtu.be/{result['youtube_id']}" if result["youtube_id"] else None
            }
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
    status_data = tasks[task_id]
    # Log progress for debugging
    if status_data["status"] == "processing":
        print(f"[Status Check] {task_id}: {status_data.get('progress_msg', 'Starting...')}")
    return status_data

@app.get("/download/{task_id}")
async def download_video(task_id: str):
    if task_id not in tasks or tasks[task_id]["status"] != "completed":
        raise HTTPException(status_code=404, detail="Video not ready or not found")
    
    return FileResponse(tasks[task_id]["path"], media_type="video/mp4", filename=f"video_{task_id}.mp4")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
