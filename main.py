from fastapi import FastAPI
from upload import router as upload_router
from search import router as search_router

app = FastAPI()

app.include_router(upload_router)
app.include_router(search_router)

@app.get("/")
def home():
    return {"message": "Backend is running"}