import pandas as pd

#Load the cleaned dataset
df = pd.read_csv(
    "data/unemployment_clean.csv",
    parse_dates=["date"]
)

#Display basic information
print("DATASET SHAPE:")
print(df.shape)

print("\nAVAILABLE REGIONS:")
print(df["province"].unique())

# converting Saskatchewan data
saskatchewan = df[
    df["province"] == "Saskatchewan"
]

#Calculate average unemployment rate
average_rate = saskatchewan[
    "unemployment_rate"
].mean()

#the result
print("\nSASKATCHEWAN ANALYSIS:")
print(
    f"Average unemployment rate: {average_rate:.2f}%"
)

#Select Canada's unemployment data
canada = df[
    df["province"] == "Canada"
]

# Calculate Canada's average unemployment rate
canada_average = canada[
    "unemployment_rate"
].mean()

# Calculate the difference
difference = average_rate - canada_average

# Print the comparison
print("\nSASKATCHEWAN VS CANADA:")

print(f"Saskatchewan average: {average_rate:.2f}%")
print(f"Canada average: {canada_average:.2f}%")

print(f"Difference: {difference:+.2f} percentage points")

#Interpret the comparison

if difference < 0:
    print(
        "Saskatchewan had a lower average "
        "unemployment rate than Canada."
    )

elif difference > 0:
    print(
        "Saskatchewan had a higher average "
        "unemployment rate than Canada."
    )

else:
    print(
        "Saskatchewan and Canada had equal "
        "average unemployment rates."
    )

    