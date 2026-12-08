
import pandas as pd

# Load original dataset
df = pd.read_csv("data/water_potability.csv")

print("ORIGINAL DATASET SHAPE:", df.shape)

# 1. Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Remove duplicate records, if present
df = df.drop_duplicates()

# 2. Check missing values before preprocessing
print("\nMISSING VALUES BEFORE:")
print(df.isnull().sum())

# 3. Handle missing values using median
for column in df.columns:
    if df[column].isnull().any():
        median_value = df[column].median()
        df[column] = df[column].fillna(median_value)

# 4. Separate input features and target
X = df.drop("Potability", axis=1)
y = df["Potability"]

# 5. Check missing values after preprocessing
print("\nMISSING VALUES AFTER:")
print(df.isnull().sum())

# 6. Display final dataset information
print("\nFINAL DATASET SHAPE:", df.shape)

print("\nINPUT FEATURES:")
print(X.columns.tolist())

print("\nTARGET VARIABLE:")
print(y.name)

# 7. Save processed dataset
df.to_csv("outputs/cleaned_water_potability.csv", index=False)

print("\nCleaned dataset saved successfully!")
