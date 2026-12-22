
import pandas as pd

# Load scraped dataset
df = pd.read_csv("books_dataset.csv")

print("========== DATA QUALITY REPORT ==========")

# 1. Dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# 2. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 4. Data types
print("\nData Types:")
print(df.dtypes)

# 5. Price statistics
print("\nPrice Statistics:")
print(df["Price GBP"].describe())

# 6. Rating distribution
print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

# 7. Availability distribution
print("\nAvailability Distribution:")
print(df["Availability"].value_counts())

print("\n========== REPORT COMPLETED ==========")
