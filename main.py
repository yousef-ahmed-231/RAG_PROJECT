#the gate to the project
#Fast Api is to make a certain function that user can interact with
from fastapi import FastAPI
app = FastAPI()
@app.get("/welcome")
def welcome():
    return {
        "message" : "Hello world"
    }