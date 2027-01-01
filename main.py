from fastapi import FastAPI, Depends, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from sqlalchemy import text
from sqlalchemy.orm import Session
from db.session import get_db


app = FastAPI(
    title="Chasqui",
    description="Webhook Delivery System",
    version="1.0.0",
)

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/health/app")
async def app_health_check():
    return {
        "status": "running",
        "application": "Webhook Delivery System",
    }

@app.get("/health/db")
def check_db_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "connected"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database connection failed: {str(e)}")


@app.get("/endpoint/register")
def endpoint_registration(request):
    return templates.TemplateResponse(
        request, "wds_endpoint_registration.html", {"ep_reg_obj_list": []}
    )