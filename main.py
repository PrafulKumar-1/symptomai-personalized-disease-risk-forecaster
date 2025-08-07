
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic patient data
np.random.seed(42)
n_samples = 100

data = {
    'age': np.random.randint(20, 80, n_samples),
    'gender': np.random.choice(['Male', 'Female'], n_samples),
    'smoker': np.random.choice([True, False], n_samples),
    'symptom_1': np.random.choice([True, False], n_samples),
    'symptom_2': np.random.choice([True, False], n_samples),
    'family_history': np.random.choice([True, False], n_samples),
    'disease_risk': np.random.choice([True, False], n_samples, p=[0.2, 0.8])  # Simulate lower risk
}

df = pd.DataFrame(data)

# Convert categorical features to numerical
df['gender'] = df['gender'].map({'Male': 0, 'Female': 1})
df['smoker'] = df['smoker'].astype(int)
df['symptom_1'] = df['symptom_1'].astype(int)
df['symptom_2'] = df['symptom_2'].astype(int)
df['family_history'] = df['family_history'].astype(int)
df['disease_risk'] = df['disease_risk'].astype(int)

# Prepare features (X) and target (y)
X = df[['age', 'gender', 'smoker', 'symptom_1', 'symptom_2', 'family_history']]
y = df['disease_risk']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")

print("Classification Report:")
print(classification_report(y_test, y_pred))

# Generate a confusion matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

# Example of generating a risk report for a new patient
new_patient = pd.DataFrame({
    'age': [55],
    'gender': [0],  # Male
    'smoker': [1],  # True
    'symptom_1': [1], # True
    'symptom_2': [0], # False
    'family_history': [1] # True
})

# Predict the probability of disease risk for the new patient
risk_probability = model.predict_proba(new_patient)[0][1]

print("\nRisk Report for New Patient:")
print(f"Predicted probability of disease risk: {risk_probability:.2f}")

if risk_probability > 0.7:
    print("High risk: Further investigation recommended.")
elif risk_probability > 0.4:
    print("Moderate risk: Consider lifestyle changes and monitoring.")
else:
    print("Low risk: Continue with regular check-ups.")