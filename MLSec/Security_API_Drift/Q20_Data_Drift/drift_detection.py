#pip install -r requirements.txt


import pandas as pd
import numpy as np

# ==========================================
# 1. REFERENCE DATA
# ==========================================

reference_data = pd.DataFrame({
    "Soil_Moisture": [20, 22, 25, 21, 24, 23, 26, 22, 25, 24]
})

reference_data.to_csv("reference.csv", index=False)


# ==========================================
# 2. NEW INCOMING DATA
# ==========================================

current_data = pd.DataFrame({
    "Soil_Moisture": [35, 38, 40, 36, 42, 39, 41, 37, 43, 40]
})

current_data.to_csv("current.csv", index=False)


# ==========================================
# 3. LOAD DATASETS
# ==========================================

reference = pd.read_csv("reference.csv")
current = pd.read_csv("current.csv")

print("Reference Data:")
print(reference)

print("\nCurrent Data:")
print(current)


# ==========================================
# 4. CALCULATE STATISTICS
# ==========================================

reference_mean = reference["Soil_Moisture"].mean()
current_mean = current["Soil_Moisture"].mean()

reference_std = reference["Soil_Moisture"].std()
current_std = current["Soil_Moisture"].std()

print("\nReference Mean:", reference_mean)
print("Current Mean:", current_mean)

print("Reference Standard Deviation:", reference_std)
print("Current Standard Deviation:", current_std)


# ==========================================
# 5. CALCULATE DATA DRIFT
# ==========================================

mean_change = (
    abs(current_mean - reference_mean)
    / abs(reference_mean)
) * 100

std_change = (
    abs(current_std - reference_std)
    / reference_std
) * 100 if reference_std != 0 else 0

print("\nMean Change:", round(mean_change, 2), "%")
print("Standard Deviation Change:", round(std_change, 2), "%")


# ==========================================
# 6. DETECT DATA DRIFT
# ==========================================

if mean_change > 20 or std_change > 30:
    print("\nDATA DRIFT DETECTED!")
else:
    print("\nNO SIGNIFICANT DATA DRIFT DETECTED!")


# ==========================================
# 7. FINAL RESULT
# ==========================================

print("\nData Drift Analysis Completed!")
