from fastapi import FastAPI
from routes import router
import uvicorn
from redis_connection import connect_api

app = FastAPI()

app.include_router(router)

if __name__ == "__main__":
    connect_api()

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)