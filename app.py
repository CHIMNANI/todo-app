from fastapi import FastAPI
from pydantic import BaseModel
import joblib

#load model 
model = joblib.load('linear_model.pkl')
 
#Create FastAPI 
app = FastAPI()
 
#Create Home endpoint 
@app.get('/')
def home():
    return{"message":"Welcome to the tip Analysis API"}