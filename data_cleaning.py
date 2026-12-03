
import pandas as pd
import os

print("=" * 50)
print("       DATA CLEANING PROJECT")
print("=" * 50)

# Step 1: Load the dataset
print("\n1. Loading the dataset...")

df = pd.read_csv("messy_sales.csv")

print("\nOriginal Dataset:")
print(df)

# Step 2: Check original dataset information
print("\n2. Original Dataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 3: Remove duplicate records
print("\n3. Removing duplicate records...")

before_duplicates = len(df)

df = df.drop_duplicates()

removed_duplicates = before_duplicates - len(df)

print("Duplicates removed:", removed_duplicates)

# Step 4: Clean text columns
print("\n4. Cleaning text data...")

df["Customer"] = df["Customer"].str.strip().str.title()
df["Product"] = df["Product"].str.strip().str.title()

# Replace missing customer names
df["Customer"] = df["Customer"].fillna("Unknown")

# Step 5: Handle invalid quantities
print("\n5. Handling invalid quantities...")

df.loc[df["Quantity"] <= 0, "Quantity"] = pd.NA

# Step 6: Handle missing values
print("\n6. Handling missing values...")

df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Price"] = df["Price"].fillna(
    df["Price"].median()
)

print("Missing values handled successfully!")

# Step 7: Convert data types
print("\n7. Converting data types...")

df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)

# Step 8: Create a new column
print("\n8. Creating Total Sales column...")

df["Total_Sales"] = df["Quantity"] * df["Price"]

# Step 9: Verify cleaned dataset
print("\n9. Cleaned Dataset:")
print(df)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicate Records:")
print(df.duplicated().sum())

# Step 10: Save cleaned dataset
print("\n10. Saving cleaned dataset...")

os.makedirs("cleaned_data", exist_ok=True)

df.to_csv(
    "cleaned_data/cleaned_sales.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

# Step 11: Generate cleaning summary
print("\n" + "=" * 50)
print("          CLEANING SUMMARY")
print("=" * 50)

print("Original records:", before_duplicates)
print("Duplicates removed:", removed_duplicates)
print("Final records:", len(df))
print("Total columns:", len(df.columns))
print("Missing values remaining:", df.isnull().sum().sum())

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
print("=" * 50)
