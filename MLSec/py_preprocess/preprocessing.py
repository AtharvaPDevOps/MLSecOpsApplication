#pip install pandas numpy scikit-learn


import pandas as pd
import numpy as np

from sklearn.preprocessing import MinMaxScaler, LabelEncoder

# ==================================================
# 1. CREATE SMALL SAMPLE DATASETS
# ==================================================

# HEAT WAVE DATASET
heatwave = pd.DataFrame({
    "Date": ["01-04", "02-04", "03-04", "04-04", "05-04"],
    "City": ["Mumbai", "Mumbai", "Pune", "Pune", "Nashik"],
    "Temperature": [38, 42, np.nan, 40, 44],
    "Humidity": [45, 35, 50, np.nan, 30],
    "WindSpeed": [12, 10, 15, 11, 8]
})

heatwave.to_csv("heatwave.csv", index=False)


# SUGARCANE IRRIGATION DATASET
irrigation = pd.DataFrame({
    "Soil_Moisture": [20, 35, 15, 40, 20],
    "Temperature": [35, 32, 38, 30, 35],
    "Humidity": [40, 55, 35, 60, 40],
    "Irrigation": ["Yes", "No", "Yes", "No", "Yes"]
})

irrigation.loc[2, "Soil_Moisture"] = np.nan

irrigation.to_csv("irrigation.csv", index=False)


# SATELLITE TELEMETRY DATASET
satellite = pd.DataFrame({
    "Satellite_ID": [101, 102, 103, 104, 105],
    "Voltage": [12.5, 13.0, np.nan, 11.8, 14.0],
    "Temperature": [40, 45, 50, 38, 60],
    "Signal_Strength": [80, 75, 90, 85, 60],
    "Status": ["Normal", "Normal", "Fault", "Normal", "Fault"]
})

satellite.to_csv("satellite.csv", index=False)


# URINE TEST DATASET
urine = pd.DataFrame({
    "Glucose": ["Negative", "Positive", "Negative",
                "Positive", "Negative"],
    "Protein": ["Negative", "Negative", "Positive",
                "Negative", np.nan],
    "Color": ["Yellow", "Yellow", "Dark", "Dark", "Yellow"],
    "Health_Status": ["Normal", "Abnormal", "Abnormal",
                      "Abnormal", "Normal"]
})

urine.to_csv("urine.csv", index=False)


print("All sample datasets created successfully!")


# ==================================================
# 2. HEAT WAVE DATA PREPROCESSING
# QUESTION 6
# ==================================================

print("\n========== HEAT WAVE PREPROCESSING ==========")

df_heat = pd.read_csv("heatwave.csv")

print("\nOriginal Dataset:")
print(df_heat)

# Check missing values
print("\nMissing Values:")
print(df_heat.isnull().sum())

# Replace missing numerical values with mean
df_heat["Temperature"] = df_heat["Temperature"].fillna(
    df_heat["Temperature"].mean()
)

df_heat["Humidity"] = df_heat["Humidity"].fillna(
    df_heat["Humidity"].mean()
)

# Normalize temperature-related features
scaler = MinMaxScaler()

df_heat[["Temperature", "Humidity", "WindSpeed"]] = (
    scaler.fit_transform(
        df_heat[["Temperature", "Humidity", "WindSpeed"]]
    )
)

print("\nProcessed Heat Wave Dataset:")
print(df_heat)

df_heat.to_csv("processed_heatwave.csv", index=False)


# ==================================================
# 3. SUGARCANE IRRIGATION PREPROCESSING
# QUESTION 7
# ==================================================

print("\n========== IRRIGATION PREPROCESSING ==========")

df_irrigation = pd.read_csv("irrigation.csv")

print("\nOriginal Dataset:")
print(df_irrigation)

# Check missing values
print("\nMissing Values:")
print(df_irrigation.isnull().sum())

# Remove duplicate records
df_irrigation = df_irrigation.drop_duplicates()

# Handle missing values
df_irrigation["Soil_Moisture"] = (
    df_irrigation["Soil_Moisture"].fillna(
        df_irrigation["Soil_Moisture"].mean()
    )
)

# Feature selection
selected_features = [
    "Soil_Moisture",
    "Temperature",
    "Humidity",
    "Irrigation"
]

df_irrigation = df_irrigation[selected_features]

print("\nProcessed Irrigation Dataset:")
print(df_irrigation)

df_irrigation.to_csv("processed_irrigation.csv", index=False)


# ==================================================
# 4. SATELLITE DATA PREPROCESSING
# QUESTION 8
# ==================================================

print("\n========== SATELLITE PREPROCESSING ==========")

df_satellite = pd.read_csv("satellite.csv")

print("\nOriginal Dataset:")
print(df_satellite)

# Check missing values
print("\nMissing Values:")
print(df_satellite.isnull().sum())

# Fill missing numerical values with mean
df_satellite["Voltage"] = df_satellite["Voltage"].fillna(
    df_satellite["Voltage"].mean()
)

# Feature selection
df_satellite = df_satellite[
    ["Voltage", "Temperature", "Signal_Strength", "Status"]
]

# Normalize numerical features
scaler = MinMaxScaler()

df_satellite[
    ["Voltage", "Temperature", "Signal_Strength"]
] = scaler.fit_transform(
    df_satellite[
        ["Voltage", "Temperature", "Signal_Strength"]
    ]
)

print("\nProcessed Satellite Dataset:")
print(df_satellite)

df_satellite.to_csv("processed_satellite.csv", index=False)


# ==================================================
# 5. URINE TEST DATA PREPROCESSING
# QUESTION 9
# ==================================================

print("\n========== URINE TEST PREPROCESSING ==========")

df_urine = pd.read_csv("urine.csv")

print("\nOriginal Dataset:")
print(df_urine)

# Check missing values
print("\nMissing Values:")
print(df_urine.isnull().sum())

# Fill missing categorical values with mode
df_urine["Protein"] = df_urine["Protein"].fillna(
    df_urine["Protein"].mode()[0]
)

# Encode categorical columns
encoder = LabelEncoder()

categorical_columns = [
    "Glucose",
    "Protein",
    "Color",
    "Health_Status"
]

for column in categorical_columns:
    df_urine[column] = encoder.fit_transform(
        df_urine[column]
    )

print("\nEncoded Urine Dataset:")
print(df_urine)

# Separate features and target
X = df_urine.drop("Health_Status", axis=1)
y = df_urine["Health_Status"]

print("\nFeatures (X):")
print(X)

print("\nTarget (y):")
print(y)

df_urine.to_csv("processed_urine.csv", index=False)


# ==================================================
# 6. FINAL OUTPUT
# ==================================================

print("\n====================================")
print("ALL DATASETS PREPROCESSED SUCCESSFULLY")
print("====================================")

print("""
Generated Files:

1. processed_heatwave.csv
2. processed_irrigation.csv
3. processed_satellite.csv
4. processed_urine.csv
""")
