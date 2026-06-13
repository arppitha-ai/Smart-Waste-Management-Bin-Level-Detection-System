import random
import csv
from datetime import datetime

BIN_HEIGHT = 30

distance = random.randint(2, 30)

fill_percentage = ((BIN_HEIGHT - distance) / BIN_HEIGHT) * 100

if fill_percentage < 30:
    status = "Empty"
elif fill_percentage < 70:
    status = "Half Full"
elif fill_percentage < 90:
    status = "Nearly Full"
else:
    status = "Full"

alert = "YES" if fill_percentage >= 80 else "NO"

print("\nSMART WASTE MANAGEMENT SYSTEM")
print("=" * 40)

print(f"Distance Reading : {distance} cm")
print(f"Fill Percentage  : {fill_percentage:.2f}%")
print(f"Bin Status       : {status}")
print(f"Alert Status     : {alert}")

with open("data/bin_log.csv", "a", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        datetime.now(),
        distance,
        round(fill_percentage, 2),
        status,
        alert
    ])

print("\nData saved to data/bin_log.csv")