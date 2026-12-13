from fastapi import FastAPI

app = FastAPI(
    title="BabyNest API",
    description="A baby monitoring and tracking application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to BabyNest API",
        "status": "Running"
    }

@app.get("/baby/profile")
def baby_profile():
    return {
        "baby_name": "My Baby",
        "gender": "Male",
        "birth_weight": "3.7 kg"
    }