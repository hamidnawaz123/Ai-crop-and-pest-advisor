"""
main.py
FastAPI server for AI Crop & Pest Advisor
Run: uvicorn main:app --reload
"""

from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pipeline import run_pipeline
import uvicorn

app = FastAPI(title="AI Crop & Pest Advisor", version="1.0.0")

# Serve the frontend
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def index():
    return FileResponse("static/index.html")


@app.post("/diagnose")
async def diagnose(
    query: str = Form(..., description="Describe the crop problem"),
    location: str = Form("", description="Farmer's city/location for weather"),
    image: UploadFile | None = File(None, description="Crop photo (optional)"),
):
    """
    Main diagnosis endpoint.
    Accepts: crop problem description + optional image + location
    Returns: diagnosis, treatment, weather, sources
    """
    if not query.strip():
        raise HTTPException(status_code=400, detail="Please describe the crop problem.")

    # Read image bytes if uploaded
    image_bytes = None
    image_mime = "image/jpeg"
    if image and image.filename:
        image_bytes = await image.read()
        image_mime = image.content_type or "image/jpeg"

    try:
        result = run_pipeline(
            user_query=query,
            location=location,
            image_bytes=image_bytes,
            image_mime=image_mime,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health():
    return {"status": "ok", "service": "AI Crop & Pest Advisor"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
