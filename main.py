from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"data": {"name": "Ahmad"}}


@app.get("/about")
def about():
    return {"about": "This is a simple FastAPI application."}

