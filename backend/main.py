from fastapi import FastAPI

from .routes.ocr_routes import router as ocr_router
from .routes.evaluation_routes import router as eval_router
from .routes.health_routes import router as health_router
from .db.session import Base, engine


def create_db_tables():
    Base.metadata.create_all(bind=engine)


create_db_tables()

app = FastAPI(title="OCR Comparative Testing API")
app.include_router(ocr_router, prefix="/ocr", tags=["ocr"])
app.include_router(eval_router, prefix="/evaluate", tags=["evaluate"])
app.include_router(health_router, tags=["health"])
