# 📊 Predicting Student Exam Grades using Random Forest
# Author: ChrisTech (example project)

# Step 1: Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Step 2: Create dataset (replace with your real student data if available)
data = {
    "Quiz_Avg": [70, 85, 60, 90, 75, 88, 92, 65, 78, 80, 55, 95, 68, 73, 89],
    "Assignment_Avg": [80, 88, 65, 92, 70, 90, 95, 60, 76, 85, 50, 96, 72, 78, 91],
    "Attendance": [90, 95, 70, 98, 85, 97, 99, 72, 88, 92, 65, 100, 75, 83, 97],
    "Final_Grade": [75, 90, 62, 95, 78, 93, 97, 65, 80, 87, 55, 98, 68, 76, 92],
}
df = pd.DataFrame(data)
print("📌 Sample Data:")
print(df.head(), "\n")

# Step 3: Define features (X) and target (y)
X = df[["Quiz_Avg", "Assignment_Avg", "Attendance"]]
y = df["Final_Grade"]

# Step 4: Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 5: Train the Random Forest model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 6: Make predictions
y_pred = model.predict(X_test)

print("✅ Actual Grades:", list(y_test))
print("🤖 Predicted Grades:", list(np.round(y_pred, 2)), "\n")

# Step 7: Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("📉 Mean Squared Error:", round(mse, 2))
print("📈 R² Score:", round(r2, 2), "\n")

# Step 8: Predict grade for a new student
# Example: Quiz=82, Assignment=85, Attendance=93
new_student = [[82, 85, 93]]
predicted_grade = model.predict(new_student)
print("🎯 Predicted Final Grade for new student:", round(predicted_grade[0], 2), "\n")

# Step 9: Visualization (Actual vs Predicted)
plt.scatter(y_test, y_pred, color="blue", label="Predicted")
plt.plot(
    [min(y_test), max(y_test)],
    [min(y_test), max(y_test)],
    color="red",
    linewidth=2,
    label="Perfect Prediction Line",
)
plt.xlabel("Actual Grades")
plt.ylabel("Predicted Grades")
plt.title("Actual vs Predicted Student Grades (Random Forest)")
plt.legend()
plt.show()
