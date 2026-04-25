from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

# @app.get("/contact")
# def contact():
#     return {"message": "Contact us at example@email.com"}


