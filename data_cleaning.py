
import pandas as pd
import os

# Step 1: Load match dataset
input_file = "dataset/processed/world_cup_matches.csv"

if not os.path.exists(input_file):
    print("ERROR: Match CSV file not found!")
    print("Run odi_project.py first.")
    raise SystemExit

df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# Step 2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Check duplicates
print("\nDuplicate Records:", df.duplicated().sum())

# Step 4: Remove duplicate records
df = df.drop_duplicates()

# Step 5: Convert date column
df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

# Step 6: Remove extra spaces from text columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Step 7: Check cleaned data
print("\nCleaned Dataset Shape:", df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Step 8: Save cleaned dataset
output_file = "dataset/processed/cleaned_world_cup_matches.csv"

df.to_csv(output_file, index=False)

print("\nData Cleaning Completed Successfully!")
print("Saved:", output_file)
