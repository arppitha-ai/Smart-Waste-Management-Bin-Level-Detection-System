import pandas as pd
import matplotlib.pyplot as plt
import os

# Create outputs folder if it does not exist
os.makedirs("outputs", exist_ok=True)

# Read CSV file
df = pd.read_csv(
    "data/bin_log.csv",
    header=None,
    names=[
        "Timestamp",
        "Distance",
        "FillPercentage",
        "Status",
        "Alert"
    ]
)

# Create chart
plt.figure(figsize=(10, 5))

plt.plot(
    df["FillPercentage"],
    marker="o",
    linewidth=2
)

plt.title("Smart Waste Bin Fill Level Trend")
plt.xlabel("Reading Number")
plt.ylabel("Fill Percentage (%)")
plt.grid(True)

# Save chart
plt.savefig(
    "outputs/waste_level_chart.png",
    bbox_inches="tight"
)

# Close chart (important)
plt.close()

print("\nChart saved successfully.")
print("Location: outputs/waste_level_chart.png")