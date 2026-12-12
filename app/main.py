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