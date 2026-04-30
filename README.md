# 🎬 AI Video Creation Studio: The Future of Automated Content

![Project Banner](https://img.shields.io/badge/Status-Stable-success?style=for-the-badge)
![AI-Powered](https://img.shields.io/badge/AI-Google_Gemini-blue?style=for-the-badge)
![Rendering](https://img.shields.io/badge/Engine-Procedural_Graphics-blueviolet?style=for-the-badge)

A high-performance, fully automated pipeline designed to transform a single text prompt into professional, cinematic educational videos and social media shorts. This studio eliminates traditional production bottlenecks by combining **Generative AI** for creative direction with **Deterministic Procedural Rendering** for visual excellence.

---

## 🚀 The Vision

Traditional video creation relies on expensive stock footage or artifact-heavy AI video generation. **AI Video Creation Studio** takes a different path:
- **Procedural Motion Graphics**: Every frame is mathematically rendered using a custom-built canvas engine, ensuring crisp, professional visuals without AI "hallucinations."
- **End-to-End Automation**: From scriptwriting and voice synthesis to video assembly and YouTube publishing—everything is handled in a single execution flow.

---

## ✨ Key Features

- **🧠 Intelligent Scripting**: Leverages Gemini 1.5 Flash/Pro to generate structured scripts with logical scene breakdowns, SEO-optimized metadata, and narrator directions.
- **🎙️ Neural Voice Synthesis**: High-quality narration using `edge-tts` with professional delivery styles.
- **🎨 Procedural Visual Engine**: Dynamic background generation, kinetic typography, and animated infographics (Flowcharts, Graphs, Grids).
- **📱 Responsive Layouts**: Support for both **Landscape (16:9)** and **Portrait (9:16)** orientations (YouTube, Reels, TikTok).
- **🚀 Automated YouTube Pipeline**: Full OAuth2 integration for uploading videos, setting thumbnails, and managing SEO tags.
- **✨ Glassmorphic Dashboard**: A premium, real-time web interface for monitoring generation progress and downloading outputs.

---

## 🛠 Pipeline Architecture

The studio operates as a multi-stage deterministic pipeline orchestrated by a central controller.

### 🔄 High-Level Pipeline Flow
The following diagram illustrates the lifecycle of a video from prompt to publication.

```mermaid
graph TD
    %% Start
    Start((User Prompt)) --> Input[Topic, Genre, Duration, Orientation]
    
    %% Stage 1: Scripting
    subgraph Stage1 [1. Scripting & AI Direction]
        Input --> Gemini[Google Gemini AI]
        Gemini --> Script[Structured JSON Script]
        Script --> Metadata[SEO Titles, Descs, Tags]
    end
    
    %% Stage 2: Scene Processing
    subgraph Stage2 [2. Distributed Scene Processing]
        Script --> SceneLoop{For Each Scene}
        SceneLoop --> TTS[Audio Engine: TTS Synthesis]
        SceneLoop --> Proc[Canvas Engine: Procedural Graphics]
        TTS --> Mix[Scene Buffer]
        Proc --> Mix
    end
    
    %% Stage 3: Assembly
    subgraph Stage3 [3. Master Assembly]
        Mix --> MoviePy[MoviePy Assembly]
        MoviePy --> Transition[Crossfade & Post-Processing]
        Transition --> Render[Final MP4 Export]
    end
    
    %% Stage 4: Publishing
    subgraph Stage4 [4. Automated Publishing]
        Render --> Visual[Visual Engine: Thumbnail Gen]
        Visual --> YouTube[YouTube Engine: OAuth2 Upload]
        YouTube --> Live((Video Live!))
    end

    %% Styles
    style Stage1 fill:#f5f3ff,stroke:#7c3aed
    style Stage2 fill:#eff6ff,stroke:#2563eb
    style Stage3 fill:#ecfdf5,stroke:#059669
    style Stage4 fill:#fffbeb,stroke:#d97706
```

### 🏛 Internal Component Diagram
The system follows a modular "Engine" pattern, ensuring high maintainability and stability.

```mermaid
graph LR
    subgraph Frontend_Layer [User Interface]
        UI[Glassmorphic Web UI]
        API_Call[FastAPI Async Client]
    end

    subgraph Orchestration_Layer [Control Center]
        Orch[Video Orchestrator]
        Task[Background Worker]
    end

    subgraph Engine_Layer [Core Modules]
        S_Eng[Script Engine]
        A_Eng[Audio Engine]
        V_Eng[Video Engine]
        Vis_Eng[Visual Engine]
        YT_Eng[YouTube Engine]
    end

    UI --> API_Call
    API_Call --> Task
    Task --> Orch
    
    Orch --> S_Eng
    Orch --> A_Eng
    Orch --> V_Eng
    Orch --> Vis_Eng
    Orch --> YT_Eng
    
    V_Eng --> MoviePy[MoviePy/FFMPEG]
    S_Eng --> Gemini[Gemini API]
```

---

## 📂 Project Structure

```text
├── engine/
│   ├── script_engine.py   # AI creative direction (Gemini API)
│   ├── audio_engine.py    # Neural TTS & BGM mixing
│   ├── canvas_engine.py   # Mathematical frame rendering (PIL/NumPy)
│   ├── visual_engine.py   # AI Image fetching & Thumbnail design
│   ├── video_engine.py    # MoviePy orchestration & FFMPEG rendering
│   └── youtube_engine.py  # OAuth2 YouTube Data API v3 integration
├── orchestrator.py        # Central pipeline manager
├── main.py                # FastAPI backend & Task management
├── index.html             # Modern Glassmorphic Frontend
├── style.css              # Premium CSS Design System
└── outputs/               # Completed video repository
```

---

## ⚙️ Setup & Installation

### 1. Prerequisites
- **Python**: 3.10 or higher.
- **FFMPEG**: Required for video encoding (ensure it's in your system PATH).
- **Google Cloud**: Enable Gemini API and YouTube Data API v3.

### 2. Environment Setup
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_google_gemini_api_key
```

### 3. YouTube Authentication
1. Download your `client_secrets.json` from the Google Cloud Console.
2. Place it in the project root.
3. On first run, the system will open a browser for OAuth2 authentication and save a `token.pickle` for future use.

### 4. Install & Run
```bash
# Install dependencies
pip install -r requirements.txt

# Start the studio
python main.py
```
*Access the interface at `http://localhost:8000` or open `index.html` directly.*

---

## 🧪 Technology Stack

- **Framework**: FastAPI (Asynchronous Python)
- **AI**: Google Gemini 1.5 (Creative Core)
- **Visual Rendering**: PIL (Pillow), NumPy (Mathematical Visuals)
- **Video Assembly**: MoviePy, FFMPEG
- **Audio**: Edge-TTS (Neural Synthesis)
- **Frontend**: Vanilla HTML5/CSS3 (Glassmorphic Design), JavaScript

---

## 🛡 Stability & Performance
The engine utilizes **Sequential Scene Buffering**. Unlike naive video generation scripts that try to render everything at once, this system renders each scene independently to a buffer, preventing memory leaks and FFMPEG process hangs on consumer-grade hardware.

---
*Developed for creators who demand high-performance, deterministic automation.*
