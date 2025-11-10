# app.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import time
import json
import os

MODEL_PATH = os.path.join("models", "rf_iris.joblib")

class RequestIn(BaseModel):
    data: list

app = FastAPI()

# Load model (ensure training created the model)
model = joblib.load(MODEL_PATH)

@app.get("/")
def read_root():
    return {"status": "ok"}

@app.post("/predict")
def predict(req: RequestIn):
    arr = np.array(req.data)
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    preds = model.predict(arr)
    log_entry = {"input": arr.tolist(), "pred": preds.tolist(), "time": time.time()}
    with open("predictions.log", "a") as f:
        f.write(json.dumps(log_entry) + "\n")
    return {"predictions": preds.tolist()}
