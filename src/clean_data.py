import pandas as pd

# Step 1: Read the original CSV
df = pd.read_csv("data/unemployment.csv")

print("Original dataset shape:")
print(df.shape)

# Step 2: Filter for unemployment rates
unemployment = df[
    (df["Labour force characteristics"] == "Unemployment rate")
    & (df["Data type"] == "Seasonally adjusted")
].copy()

print("\nFiltered dataset shape:")
print(unemployment.shape)

# Step 3: Display the first 5 rows
print("\nFIRST FIVE ROWS:")
print(unemployment.head())

#Step 4: reducing  the unnecessary columms got get the accurate data for analysis
unemployment = unemployment[
    ["REF_DATE", "GEO", "VALUE"]
]

print("\nAFTER SELECTING COLUMNS:")
print(unemployment.head())

print("\nNEW DATASET SHAPE:")
print(unemployment.shape)

# Step 5: Rename columns for easier analysis
unemployment = unemployment.rename(columns={
    "REF_DATE": "date",
    "GEO": "province",
    "VALUE": "unemployment_rate"
})

print("\nRENAMED DATASET:")
print(unemployment.head().to_string(index=False))

# Step 6: Data type conversion
unemployment["date"] = pd.to_datetime(
    unemployment["date"],
    format="%Y-%m"
)

unemployment["unemployment_rate"] = pd.to_numeric(
    unemployment["unemployment_rate"],
    errors="coerce"
)

print("\nDATA TYPES:")
print(unemployment.dtypes)


# Step 7: Check for missing values

print("\nMISSING VALUES:")
print(unemployment.isnull().sum())

# Check for duplicate province-month combinations
duplicates = unemployment.duplicated(
    subset=["date", "province"]
).sum()

print("\nDUPLICATE RECORDS:")
print(duplicates)

# Remove rows with missing essential values
unemployment = unemployment.dropna(
    subset=["date", "province", "unemployment_rate"]
)

print("\nFINAL DATASET SHAPE:")
print(unemployment.shape)


# Step 8: Sort the data by province and date
unemployment = unemployment.sort_values(
    by=["province", "date"]
).reset_index(drop=True)

# Step 9: Save our cleaned dataset
unemployment.to_csv(
    "data/unemployment_clean.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

# Verify the saved file
saved_data = pd.read_csv(
    "data/unemployment_clean.csv"
)

print("\nSAVED DATASET:")
print(saved_data.head())

print("\nSAVED DATASET SHAPE:")
print(saved_data.shape)

