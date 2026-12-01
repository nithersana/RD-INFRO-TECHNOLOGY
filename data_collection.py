
import pandas as pd
import requests
import os

# Create output folder
os.makedirs("collected_data", exist_ok=True)

print("===== DATA COLLECTION PROJECT =====")

# PART 1: Collect data from CSV file

print("\n1. Collecting data from CSV file...")

csv_data = pd.read_csv("students.csv")

print("\nStudent Data:")
print(csv_data)

csv_data.to_csv(
    "collected_data/student_data.csv",
    index=False
)

print("\nCSV data collected successfully!")


# PART 2: Collect data from API

print("\n2. Collecting data from API...")

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    api_data = response.json()

    api_df = pd.json_normalize(api_data)

    print("\nAPI User Data:")
    print(api_df[["id", "name", "email", "address.city"]])

    api_df.to_csv(
        "collected_data/api_user_data.csv",
        index=False
    )

    print("\nAPI data collected successfully!")

except requests.exceptions.RequestException as error:
    print("API Error:", error)


# FINAL MESSAGE

print("\n===== DATA COLLECTION COMPLETED =====")
print("Collected files are saved in the collected_data folder.")
