
import pandas as pd

# Load the water potability dataset
df = pd.read_csv("data/water_potability.csv")

# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check target distribution
print("\nPOTABILITY DISTRIBUTION")
print(df["Potability"].value_counts())

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())
