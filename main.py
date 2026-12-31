from fastapi import FastAPI


app = FastAPI(
    title="Chasqui",
    description="Webhook Delivery System",
    version="1.0.0",
)

@app.get("/chs-health")
async def app_health_check():
    return {
        "status": "running",
        "application": "Webhook Delivery System",
    }
