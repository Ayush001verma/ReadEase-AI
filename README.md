# ReadEase AI

**A more comfortable way to read the web.**

ReadEase AI is a Chrome extension and FastAPI backend that help readers simplify text, focus on relevant content, and adjust how a page is presented. It was originally built as NeuroRead AI for the Google Big Code Hackathon accessibility track.

## What it does

| Feature | Experience |
| --- | --- |
| Text simplification | Rewrite selected text in clearer language. |
| Focus and reader modes | Emphasize the main content and reduce distractions. |
| Reading ruler | Highlight the line being read. |
| Formatting controls | Adjust typography, spacing, and visual presentation. |
| Tone analysis | Explore possible social cues and implied meaning. |
| Image explanations | Request a plain-language description of an image. |
| Voice and speech | Transcribe voice commands and read content aloud. |
| Accessibility score | Estimate cognitive reading difficulty and suggest improvements. |

AI features depend on the models available to your Groq account. Tone and accessibility scores are suggestions and can be inaccurate.

## How it fits together

```mermaid
flowchart LR
    R[Reader] --> E[Chrome extension]
    E --> A[FastAPI backend]
    A --> G[Groq API]
    A --> C[Cache]
    C -->|Memory by default| A
    A --> E
```

The extension handles page presentation and sends requests to the local backend. The backend coordinates text, image, and audio processing. Redis is optional and can provide persistent caching.

## Getting started

### Requirements

- Python 3.10 or newer
- Chrome or another Chromium-based browser
- A [Groq API key](https://console.groq.com/keys) for live AI requests

### Run the backend on Windows

From the project root, run the following in PowerShell.

```powershell
cd backend
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

If you already have a `.env` file, keep it and skip the copy command. Set `GROQ_API_KEY` in `backend/.env`, then start the API.

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

The API is available at [localhost:8000](http://localhost:8000), with interactive documentation at [localhost:8000/docs](http://localhost:8000/docs). On macOS or Linux, use `python3 -m venv venv` and `source venv/bin/activate` before installing dependencies and starting Uvicorn.

### Load the extension

1. Open `chrome://extensions/`.
2. Enable **Developer mode**.
3. Choose **Load unpacked** and select the `extension` directory.
4. Open a webpage and use the ReadEase AI controls.

### Optional Redis cache

Install the Python Redis client with `python -m pip install redis` in the backend environment and set `REDIS_URL` in `.env`. Without Redis, the backend uses an in-memory cache.
