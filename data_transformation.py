
import pandas as pd
import os

print("DATA TRANSFORMATION PROJECT")
print("=" * 40)

# Step 1: Load cleaned data
df = pd.read_csv("cleaned_data/cleaned_sales.csv")

print("\nOriginal Dataset:")
print(df)

# Step 2: Convert data types
df["Order_ID"] = df["Order_ID"].astype(int)
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)

# Step 3: Create Revenue column
df["Revenue"] = df["Price"] * df["Quantity"]

# Step 4: Create Product_Category column
df["Product_Category"] = df["Product"].apply(
    lambda x: "Electronics" if x in ["Laptop", "Mobile", "Tablet"]
    else "Accessories"
)

# Step 5: Display transformed data
print("\nTransformed Dataset:")
print(df)

# Step 6: Save transformed dataset
os.makedirs("transformed_data", exist_ok=True)

df.to_csv(
    "transformed_data/transformed_sales.csv",
    index=False
)

print("\nTransformation completed successfully!")
print("Output saved in transformed_data folder.")
