import pandas as pd
#pip install pandas
data = pd.read_csv("dataset.csv")
print("HEAT WAVE MONITORING SYSTEM")
print("\nDataset:")
print(data)

average_temp = data["Temperature"].mean()
print("\nAverage Temperature:", average_temp)

data["Heatwave_Status"] = data["Temperature"].apply(
    lambda x: "Heatwave" if x >= 40 else "Normal"
)

print("\nHeatwave Monitoring Results:")
print(data[["Date", "City", "Temperature", "Heatwave_Status"]])
print("\nHigh Temperature Records:")
print(data[data["Temperature"] >= 40])
