#pip install pandas numpy scikit-learn

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# ==========================================
# Q11: HEAT WAVE PREDICTION
# ==========================================

print("\n===== HEAT WAVE PREDICTION =====")

df = pd.read_csv("heatwave.csv")
X = df[["Temperature", "Humidity", "WindSpeed"]]
y = df["Heatwave"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n",
      classification_report(y_test, y_pred, zero_division=0))

new_data = pd.DataFrame({
    "Temperature": [44],
    "Humidity": [30],
    "WindSpeed": [8]
})

prediction = model.predict(new_data)

print("Heatwave Prediction:",
      "Yes" if prediction[0] == 1 else "No")


# ==========================================
# Q12: SUGARCANE IRRIGATION PREDICTION
# ==========================================

df = pd.read_csv("irrigation.csv")

X = df[["Soil_Moisture", "Temperature", "Humidity"]]
y = df["Irrigation"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n",
      classification_report(y_test, y_pred, zero_division=0))

new_data = pd.DataFrame({
    "Soil_Moisture": [18],
    "Temperature": [36],
    "Humidity": [40]
})

prediction = model.predict(new_data)

print("Irrigation Required:",
      "Yes" if prediction[0] == 1 else "No")

print("\nBoth models executed successfully!")
