
# DAY 5 - STUDENT PERFORMANCE DATA PREPARATION

# 1. Import libraries

import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# 2. Load the dataset

df = pd.read_csv("C:/Users/Vinothini/Desktop/python programs triaining  period/student_study_hours.csv", sep=";")

print("\nDataset loaded successfully!")

df = pd.DataFrame(df)

# 3. Display dataset

print("STUDENT PERFORMANCE DATASET")
print(df)

# 4. Inspect dataset

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Values:")
print(df.duplicated().sum())

# 5. Handle missing values

df["Study_Hours"] = df["Study_Hours"].fillna(
    df["Study_Hours"].mean()
)

df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)

df["Department"] = df["Department"].fillna(
    df["Department"].mode()[0]
)

df["Marks"] = df["Marks"].fillna(
    df["Marks"].mean()
)

# 6. Encode categorical column

encoder = LabelEncoder()

df["Department"] = encoder.fit_transform(
    df["Department"]
)

print("\nEncoded Dataset:")
print(df)

print("\nDepartment Encoding:")
for department, code in zip(
    encoder.classes_,
    encoder.transform(encoder.classes_)
):
    print(department, "=", code)

# 7. Select Features (X) and Target (y)

X = df[["Study_Hours", "Attendance", "Department"]]

y = df["Marks"]

print("\nFeatures (X):")
print(X)

print("\nTarget (y):")
print(y)

# 8. Split the dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data:")
print(X_train)

print("\nTesting Data:")
print(X_test)

print("\nTraining Target:")
print(y_train)

print("\nTesting Target:")
print(y_test)

# 9. Display final shapes

print("\nFINAL DATA SPLIT")

print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

print("\nDataset preparation completed successfully!")
