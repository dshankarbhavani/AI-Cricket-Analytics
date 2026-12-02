from machine_learning.train_model import model
import joblib
def predict_runs(wickets,balls,overs):
    input_data=[[wickets,balls,overs]]
    prediction=model.predict(input_data)
    return round(float(prediction[0]),2)

model=joblib.load("cricket_model.pkl")
def predict_runs(wickets,balls,overs):
    input_data=[[wickets,balls,overs]]
    prediction=model.predict(input_data)
    return round(float(prediction[0]),2)