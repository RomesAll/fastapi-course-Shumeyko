from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware, allow_origins=["http://192.434.343.2:6555"]
)

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)