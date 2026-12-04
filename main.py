#the gate to the project
#Fast Api is to make a certain function that user can interact with
from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv(".env")

from routes import base


app = FastAPI()
app.include_router(base.base_router)