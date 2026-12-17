
from sklearn.tree import DecisionTreeClassifier

# Training data
# [Study Hours, Attendance]
X = [
    [2, 40],
    [3, 50],
    [5, 70],
    [6, 80],
    [8, 90],
    [9, 95]
]

# Output classes
y = [
    "Fail",
    "Fail",
    "Pass",
    "Pass",
    "Pass",
    "Pass"
]

# Create classifier
model = DecisionTreeClassifier()

# Train the model
model.fit(X, y)

# Take user input
hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))

# Predict output
result = model.predict([[hours, attendance]])

print("Classifier Output:", result[0])
