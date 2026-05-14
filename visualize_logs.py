import sqlite3
import csv
from collections import defaultdict
from datetime import datetime

# Connect to the database
conn = sqlite3.connect('01-33566__2026-03-24.db')

# Read data
cursor = conn.cursor()
cursor.execute("SELECT * FROM cycles")
rows = cursor.fetchall()
conn.close()

# Get column names
conn = sqlite3.connect('01-33566__2026-03-24.db')
cursor = conn.cursor()
cursor.execute("PRAGMA table_info(cycles)")
columns = [col[1] for col in cursor.fetchall()]
conn.close()

# Convert to dict
data = [dict(zip(columns, row)) for row in rows]

# Select parameters that vary (v2, v3, v4)
params = ['v2', 'v3', 'v4']

# Calculate statistics
stats = {}
for param in params:
    values = [row[param] for row in data if row[param] is not None]
    if values:
        stats[param] = {
            'count': len(values),
            'mean': sum(values) / len(values),
            'min': min(values),
            'max': max(values),
            'std': (sum((x - sum(values)/len(values))**2 for x in values) / len(values))**0.5
        }

# Print statistics
print("Statistics for parameters:")
for param, stat in stats.items():
    print(f"{param}: Count={stat['count']}, Mean={stat['mean']:.4f}, Min={stat['min']:.4f}, Max={stat['max']:.4f}, Std={stat['std']:.4f}")

# For Cpk, we need spec limits. Since not provided, we can't calculate properly.
print("\nCpk cannot be calculated without specification limits (USL, LSL).")
print("If spec limits are known, Cpk = min( (USL - mean)/(3*std), (mean - LSL)/(3*std) )")

# Save data to CSV for potential visualization
with open('cycles_data.csv', 'w', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=columns)
    writer.writeheader()
    writer.writerows(data)

print("\nData saved to cycles_data.csv for visualization (e.g., in Excel or Python with matplotlib).")
print("To visualize time series and histograms, use Python with pandas and matplotlib:")
print("import pandas as pd")
print("import matplotlib.pyplot as plt")
print("df = pd.read_csv('cycles_data.csv')")
print("df['ts'] = pd.to_datetime(df['ts'])")
print("for param in ['v2','v3','v4']:")
print("    plt.figure()")
print("    plt.plot(df['ts'], df[param])")
print("    plt.title(f'Time Series of {param}')")
print("    plt.show()")
print("    plt.figure()")
print("    plt.hist(df[param], bins=50)")
print("    plt.title(f'Histogram of {param}')")
print("    plt.show()")