from fastapi import FastAPI
from backend.api.quiz_api import router as quiz_router
from backend.api.flashcard_api import router as flashcard_router
from backend.api.upload_api import router as upload_router
from backend.api.auth_api import router as auth_router
from backend.api.document_api import router as document_router

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Study Agent Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # prod thì set domain cụ thể
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(upload_router)
app.include_router(flashcard_router)
app.include_router(quiz_router)
app.include_router(document_router)


@app.get("/")
def root():
    return {"message": "🚀 Backend is running"}
