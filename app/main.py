from fastapi import FastAPI

app = FastAPI(title="Mock Bank")


@app.get("/health")
def health():
    return {"status": "ok"}
