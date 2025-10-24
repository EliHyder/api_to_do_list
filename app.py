from fastapi import FastAPI
from routers.to_do_list import router

app = FastAPI()

@app.get("/")
def home():
    return "Heloo Word"

app.include_router(router)