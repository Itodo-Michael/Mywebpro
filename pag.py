from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"Data":"Testing web"}


@app.get("about")
def about():
    return {"Data":"buld from scrach"}