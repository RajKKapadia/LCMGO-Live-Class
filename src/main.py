import joblib

from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel

app = FastAPI()

# Load the model
loaded_model = joblib.load("logistic_regression_model.pkl")

# Load the scaler
loaded_scaler = joblib.load("scaler.pkl")


def predict_survival(data):
    """
    Predicts survival using the loaded logistic regression model.
    Args:
      data: A pandas DataFrame containing the features for prediction.
            The DataFrame should have the same columns as the training data:
            'sex_encoded', 'class_encoded', 'age', 'fare', 'embarked_Q', 'embarked_S'.
    Returns:
      A numpy array of predictions (0 for not survived, 1 for survived).
    """
    # Scale the input data using the loaded scaler
    scaled_data = loaded_scaler.transform(data)
    # Make predictions using the loaded model
    predictions = loaded_model.predict(scaled_data)

    return predictions


@app.get("/")
async def handle_get_home():
    return "OK from get route.", 200


class InputData(BaseModel):
    sex: int
    pclass: int
    age: int
    fare: float
    embarked_q: bool
    embarked_s: bool


@app.post("/")
async def handle_post_home(input_data: InputData):
    # Create a dummy example DataFrame
    dummy_data = pd.DataFrame(
        {
            "sex_encoded": [input_data.sex],
            "class_encoded": [input_data.pclass],
            "age": [input_data.age],
            "fare": [input_data.fare],
            "embarked_Q": [input_data.embarked_q],
            "embarked_S": [input_data.embarked_s],
        }
    )
    # Make a prediction
    prediction = predict_survival(dummy_data)
    return f"Prediction (0: Not Survived, 1: Survived): {prediction[0]}", 200


@app.put("/")
async def handle_put_home():
    return "Ok from put route", 200


@app.delete("/")
async def handle_delete_home():
    return "Ok from delete route", 200
