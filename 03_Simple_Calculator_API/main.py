from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CalculatorInput(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
def calculate(data: CalculatorInput):
    num1 = data.num1
    num2 = data.num2

    if num2 == 0:
        return {
            "error": "Cannot divide by Zero"
        }

    return {
        "addition": num1 + num2,
        "substraction": num1 - num2,
        "multiplication": num1 * num2,
        "division": num1 / num2
    }