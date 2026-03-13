from fastapi import FastAPI

main = FastAPI()

@main.get("/")
def read_root():
    return {"message": "Hello FastAPI"}