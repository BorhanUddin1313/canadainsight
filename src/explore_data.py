import pandas as pd

# Read the dataset
df = pd.read_csv("data/unemployment.csv")

# First 5 rows
print("FIRST FIVE ROWS:")
print(df.head())

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# See which types of labour statistics exist
print("\nLABOUR FORCE CHARACTERISTICS:")
print(df["Labour force characteristics"].value_counts())
