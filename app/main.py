from fastapi import FastAPI
from pydantic import BaseModel ,Field

app = FastAPI(
    title="BabyNest API",
    description="A baby monitoring and tracking application",
    version="1.0.0"
)

class HomeResponse(BaseModel):
    message: str = Field(min_length=2 , 
                         max_length=100
                        )
    status: str

class WeightRecord(BaseModel):
    weight: float = Field(gt=0, le=30)
    date: str

baby_weights = []


@app.get("/", response_model=HomeResponse)
def home():
    return {
        "message": "Welcome to BabyNest API",
        "status": "Running"
    }

@app.post("/baby/weight")
def add_baby_weight(record: WeightRecord):

    baby_weights.append({
            "weight": record.weight,
            "date": record.date
    })
    
    return{
        "message": "Baby weight recorded successfully",
        "weight": record.weight,
        "date": record.date,
        "unit": "kg"
          }

@app.get("/baby/weights", tags=["Baby Weight"])
def get_baby_weights():
    return baby_weights

@app.get("/baby/weights/count")
def get_weight_count():
    return {
        "total_records": len(baby_weights)
    }


@app.get("/baby/weight/latest")
def get_latest_baby_weight():
    if not baby_weights:
        return {"message": "No baby weight records available"}

    return baby_weights[-1]


@app.get("/baby/profile")
def baby_profile():
    return {
        "baby_name": "My Baby",
        "gender": "Male",
        "birth_weight": "3.7 kg",
        "nickname": "swaraj",
        "age months": 4,
        "current_weight": "6.5 kg"
    }