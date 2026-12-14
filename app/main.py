from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="BabyNest API",
    description="A baby monitoring and tracking application",
    version="1.0.0"
)

class HomeResponse(BaseModel):
    message: str
    status: str

class WeightRecord(BaseModel):
    weight: float
    date: str


@app.get("/", response_model=HomeResponse)
def home():
    return {
        "message": "Welcome to BabyNest API",
        "status": "Running"
    }

@app.post("/baby/weight")
def add_baby_weight(record: WeightRecord):
    return{
        "message": "baby weight recoreded successfully",
        "weight": record.weight,
        "date": record.date
          }


@app.get("/baby/profile")
def baby_profile():
    return {
        "baby_name": "My Baby",
        "gender": "Male",
        "birth_weight": "3.7 kg"
    }