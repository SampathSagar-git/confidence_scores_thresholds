from fastapi import FastAPI
from confidence import check_detection

app = FastAPI()

@app.get("/")
def home():
    return{
        "message": "Confidence Score Analyzer Running"
    }


@app.get("/detect")
def detect(label:str,confidence:float,threshold:float):

    return check_detection(label,confidence,threshold)

    