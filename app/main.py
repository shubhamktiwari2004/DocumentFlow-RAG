from fastapi import FastAPI
from app.routes.upload import router as upload_router
from app.routes.query import router as query_router
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="Document Ingestion Pipeline",
    description="A standalone document ingestion pipeline built using Python and FastAPI.",
    version="1.0.0"
)

app.include_router(upload_router)
app.include_router(query_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://querydocsai.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to Document Ingestion Pipeline!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
