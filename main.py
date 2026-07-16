import pandas as pd

# Load Dataset
df = pd.read_excel('Dataset for Data Analytics.xlsx')

print("Dataset Shape: ")
print(df.shape)

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Information: ")
print(df.info())

print("\nStatistical Summary: ")
print(df.describe())

# Missing Values
print("\nMissing Values before Cleaning:")
print(df.isnull().sum())

df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

print("\nMissing Values after Cleaning:")
print(df.isnull().sum())

# Total Price Statistics
print("\nTotal Price Statistics: ")
print(df["TotalPrice"].describe())

# Outlier Detection using IQR
Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["TotalPrice"] < lower_limit) |
    (df["TotalPrice"] > upper_limit)
]

print("Number of Outliers: ", len(outliers))

print("Dataset Shape Before Removing Outliers: ", df.shape)

df = df[
    (df["TotalPrice"] >= lower_limit) &
    (df["TotalPrice"] <= upper_limit)
]

print("Dataset Shape After Removing Outliers: ", df.shape)

# Feature Engineering

# Price per item
df["PricePerItem"] = df["TotalPrice"] / df["Quantity"]

# Total cart value
df["CartValue"] = df["UnitPrice"] * df["ItemsInCart"]

# Coupon used or not
df["UsedCoupon"] = df["CouponCode"].apply(
    lambda x: 0 if x == "No Coupon" else 1
)

# Date Features
df["OrderMonth"] = df["Date"].dt.month
df["OrderYear"] = df["Date"].dt.year

# Convert datetime to date
df["Date"] = df["Date"].dt.date

# Average Item Price
df["AverageItemPrice"] = df["TotalPrice"] / df["ItemsInCart"]

print("\nNew Features Created: ")

print(df[
    [
        "PricePerItem",
        "CartValue",
        "UsedCoupon",
        "OrderMonth",
        "OrderYear",
        "AverageItemPrice",
        "Date"
    ]
].head())

print("\nFinal Dataset Shape:")
print(df.shape)

# Save Cleaned Dataset
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("Project Completed Successfully!")
print("Cleaned Dataset saved as Cleaned_Dataset.xlsx")