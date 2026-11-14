from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import config
from app.routers import analyses, content, datasets, source

app = FastAPI(title="American Chestnut API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=config.CORS_ORIGINS, allow_methods=["GET"],
                   allow_headers=["*"])
app.include_router(content.router)
app.include_router(datasets.router)
app.include_router(analyses.router)
app.include_router(source.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
