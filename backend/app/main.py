from fastapi import FastAPI

app = FastAPI(
    title="Dome API",
    description="AI-powered cybersecurity platform",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "dome-api"}