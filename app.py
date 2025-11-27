from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from PIL import Image
import io
import torch

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)


MODEL_PATH = "best.pt"  
model = torch.hub.load('ultralytics/yolov5', 'custom', path=MODEL_PATH, force_reload=True)

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    
    img_bytes = await file.read()
    img = Image.open(io.BytesIO(img_bytes))
   
    results = model(img)
    detections = results.pandas().xyxy[0]
    output = []
    for _, row in detections.iterrows():
        if row["name"] == "car":
            output.append({
                "bbox": [float(row["xmin"]), float(row["ymin"]), float(row["xmax"]), float(row["ymax"])],
                "score": float(row["confidence"]),
                "label": row["name"]
            })
    return JSONResponse(content={"detections": output})