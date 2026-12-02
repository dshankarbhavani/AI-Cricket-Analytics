# AI Cricket Analytics

An AI-powered Cricket Analytics application built using Python, FastAPI, MySQL, and Machine Learning.

## Features

- Player CRUD operations
- Top Scorer and Top Wicket Taker
- Team-wise Run Analysis
- Bowling Economy Analysis
- Player and Team Performance
- Player Rankings
- Batting Statistics
- Machine Learning-based Run Prediction

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib

## Setup

1. Clone this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Configure your MySQL database connection.
4. Start the FastAPI server:

   python -m uvicorn backend.main:app --reload

5. Open Swagger documentation:

   http://127.0.0.1:8000/docs

## Machine Learning

Uses Linear Regression to demonstrate player-run prediction based on wickets, balls faced, and overs.

The trained model is saved and loaded using Joblib.

## Project Status

Core development and API testing completed. Deployment is pending.
