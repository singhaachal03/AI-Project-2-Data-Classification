# AI Project 2 — Data Classification Using AI

## About the Project

This project is a basic Artificial Intelligence classification model developed as part of the DecodeLabs Industrial Training Program.

The model uses student information such as study hours, attendance, and previous marks to classify a student's result as **Pass** or **Fail**.

## Technologies Used

* Python
* Pandas
* Scikit-learn
* CSV Dataset
* Decision Tree Classifier

## Dataset

The dataset contains the following information:

* Study Hours
* Attendance
* Previous Marks
* Result

## How the Project Works

1. Load the student dataset from a CSV file.
2. Separate the input features from the result.
3. Split the data into training and testing sets.
4. Create a Decision Tree classification model.
5. Train the model using the training data.
6. Test the model using the testing data.
7. Calculate the model's accuracy.
8. Use the trained model to predict the result of a new student.

## Model Result

The model achieved **100% accuracy** on the current test dataset.

The model was also tested with a new student having:

* Study Hours: 6
* Attendance: 85%
* Previous Marks: 70

The predicted result was **Pass**.

## Project Files

* `dataset.csv` — Contains the student dataset.
* `project2.py` — Contains the Python code for loading, training, testing, and predicting with the classification model.

## How to Run

Install the required libraries:

```bash
python -m pip install pandas scikit-learn
```

Then run:

```bash
python project2.py
```

## Learning Outcome

This project demonstrates the basic supervised learning workflow, including dataset handling, train-test splitting, model training, classification, and prediction.
