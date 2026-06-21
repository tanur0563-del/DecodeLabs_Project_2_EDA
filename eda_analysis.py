import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

print("\n========= DATASET OVERVIEW =========")

# Display first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Dataset shape
print("\nNumber of rows and columns:")
print(df.shape)

# Column names
print("\nColumns in dataset:")
print(df.columns)

# Data types
print("\nData types:")
print(df.dtypes)


print("\n========= MISSING VALUES CHECK =========")

# Check missing values
print(df.isnull().sum())


print("\n========= DESCRIPTIVE STATISTICS =========")

# Count, mean, standard deviation, minimum, maximum etc.
print(df.describe())


print("\n========= MEDIAN VALUES =========")

# Median of numerical columns
print(df.median(numeric_only=True))


print("\n========= PRODUCT TREND ANALYSIS =========")

# Most ordered products
print(df["Product"].value_counts())


print("\n========= PAYMENT METHOD ANALYSIS =========")

# Most used payment methods
print(df["PaymentMethod"].value_counts())


print("\n========= ORDER STATUS ANALYSIS =========")

# Order status distribution
print(df["OrderStatus"].value_counts())


print("\n========= OUTLIER DETECTION (IQR METHOD) =========")

# Checking outliers in TotalPrice
Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["TotalPrice"] < lower_limit) |
    (df["TotalPrice"] > upper_limit)
]

print("Number of outliers in TotalPrice:", len(outliers))


print("\n========= FINAL OBSERVATIONS =========")

print("EDA completed successfully.")
print("The dataset statistics, trends, and outliers have been analyzed.")