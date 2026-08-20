import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the dataset
data = pd.read_csv("dataset.csv")

print("Dataset:")
print(data)

# 2. Separate input features and target
X = data[["StudyHours", "Attendance", "PreviousMarks"]]
y = data["Result"]

# 3. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Create the classification model
model = DecisionTreeClassifier(random_state=42)

# 5. Train the model
model.fit(X_train, y_train)

# 6. Make predictions
y_pred = model.predict(X_test)

# 7. Check accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")

# 8. Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 9. Test with a new student
new_student = [[6, 85, 70]]
prediction = model.predict(new_student)

print("\nNew Student Prediction:", prediction[0])