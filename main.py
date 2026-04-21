from fastapi import FastAPI, UploadFile, File, Form
import shutil
from pathlib import Path
from api_service import run_pipeline

app = FastAPI()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/predict")
async def predict(
    image: UploadFile = File(...),
    age: int = Form(...),
    sex: int = Form(...),
    bmi: float = Form(...),
    diabetes: int = Form(0),
    smoker: int = Form(0),
):
    file_path = UPLOAD_DIR / image.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    result = run_pipeline(
        image_path=str(file_path),
        age=age,
        sex=sex,
        bmi=bmi,
        diabetes=diabetes,
        smoker=smoker,
    )

    return result