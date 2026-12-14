from fastapi import FastAPI

app = FastAPI()

@app.get("/app/health")
def health():
    return {"status": "healthy"}

