"""Predict marks from study hours using a simple linear regression model."""
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


def main():
    data = pd.read_csv(Path(__file__).with_name('students.csv'))
    X = data[['StudyHours']]
    y = data['Marks']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
    model = LinearRegression().fit(X_train, y_train)
    print('Test mean absolute error:', round(mean_absolute_error(y_test, model.predict(X_test)), 2))
    try:
        hours = float(input('Enter study hours (1-10): '))
        if not 1 <= hours <= 10:
            raise ValueError
    except ValueError:
        print('Please enter a number between 1 and 10.')
        return
    prediction = model.predict(pd.DataFrame({'StudyHours': [hours]}))[0]
    print(f'Predicted marks: {max(0, min(100, prediction)):.2f}/100')


if __name__ == '__main__':
    main()
