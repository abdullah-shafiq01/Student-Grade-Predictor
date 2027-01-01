# Student Grade Predictor

A beginner machine learning project that predicts marks out of 100 from study hours using linear regression.

## Features
- Loads a small CSV Dataset
- Trains and tests a Regression Model
- Reports mean absolute error on the test set
- Accepts study hours and predicts marks

## Run locally
Install Python 3, then open a terminal in this folder:

```bash
pip install -r requirements.txt
python student_grade_predictor.py
```

Enter study hours between 1 and 10 when prompted.

## Files
- `student_grade_predictor.py`: training, evaluation and prediction
- `students.csv`: synthetic sample dataset
- `requirements.txt`: dependencies

## How it works
The model learns a straight-line relationship between study hours and marks. It uses 80% of the sample for training and 20% for testing. Mean absolute error measures the average absolute difference between predicted and actual marks on the test set.

## Limitations
The dataset is synthetic and contains only ten examples. The result is a demonstration, not a reliable prediction of real student performance. Other factors such as attendance and prior knowledge are not included .
