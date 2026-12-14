from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text
from app.database import engine

app = FastAPI()


@app.get("/health")
def check_health():
    try: 
        with engine.connect() as connection: 
            connection.execute(text("SELECT 1"))
        return{"status": "ok", "database": "connected"}
    except Exception:
        return JSONResponse(status_code=503, content={"status":"error", "database": "unreachable"})
