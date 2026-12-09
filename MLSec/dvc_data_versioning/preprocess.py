#pip install pandas dvc
import pandas as pd

df = pd.read_csv("battery.csv")

df["Temperature"] = df["Temperature"].fillna(
    df["Temperature"].mean()
)

df = df.drop_duplicates()

df = df[
    ["Battery_ID", "Temperature", "Voltage", "Capacity", "Status"]
]

df.to_csv("battery_cleaned.csv", index=False)

print("Cleaned Battery Dataset:")
print(df)
