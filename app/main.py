from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Hybrid369 VPS is running"}

