from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
import os
import shutil

from ai.face_detect import FaceDetector
from ai.face_insert import FaceInserter

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
FACE_PATH = os.path.join(BASE_DIR, "ai", "input", "face.png")
BASE_IMAGE = os.path.join(BASE_DIR, "ai", "reference", "base_illustration.png")
OUTPUT_IMAGE = os.path.join(BASE_DIR, "ai", "output", "personalised.png")

os.makedirs(UPLOAD_DIR, exist_ok=True)

face_detector = FaceDetector()
face_inserter = FaceInserter()


@app.get("/")
def home():
    return {"message": "Child Face Personalisation API running"}


@app.post("/generate")
async def generate_image(file: UploadFile = File(...)):
    try:
        upload_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Step 1: detect & crop face
        face_detector.detect_face(upload_path, FACE_PATH)

        # Step 2: insert face into illustration
        face_inserter.insert_face(
            FACE_PATH,
            BASE_IMAGE,
            OUTPUT_IMAGE
        )

        return FileResponse(OUTPUT_IMAGE, media_type="image/png")

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )
