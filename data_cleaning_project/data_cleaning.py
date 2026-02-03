import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create dirty data
data = {
    "order_id": [101, 102, 103, 103, 104, 105, 106],
    "customer_name": ["Rahul", "Amit", "Sneha", "Sneha", "Priya", "Ankit", "Riya"],
    "email": ["rahul@gmail.com", None, "sneha@gmail.com", "sneha@gmail.com", "", "ankit@gmail.com", None],
    "amount": [2500, 3000, None, None, 4000, 3500, ""],
    "order_date": ["2024-01-10", "10/01/2024", "2024/01/12", "2024/01/12", "Jan 15 2024", "2024-01-16", "invalid_date"],
    "city": ["delhi", "Delhi ", "DELHI", "DELHI", "mumbai", "Mumbai", "MUMBAI"]
}

df = pd.DataFrame(data)

print("Before Cleaning:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fix amount column
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df['amount'] = df['amount'].fillna(df['amount'].mean())

# Fix email column
df['email'] = df['email'].replace("", np.nan)
df['email'] = df['email'].fillna("not_provided")

# Standardize city
df['city'] = df['city'].str.strip().str.title()

# Fix date format
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

print("\nAfter Cleaning:")
print(df)

# Save cleaned file
df.to_csv("cleaned_sales_data.csv", index=False)

# Visualization
df.groupby("city")["amount"].sum().plot(kind='bar')
plt.title("Total Sales by City")
plt.xlabel("City")
plt.ylabel("Amount")
plt.show()
