
import os
import numpy as np
import pandas as pd

batting_file = "dataset/processed/batting_analysis.csv"
bowling_file = "dataset/processed/bowling_analysis.csv"

output_file = "dataset/processed/numpy_statistics.csv"

# Check files
if not os.path.exists(batting_file):
    print("Error: batting_analysis.csv not found.")
    raise SystemExit

if not os.path.exists(bowling_file):
    print("Error: bowling_analysis.csv not found.")
    raise SystemExit

# Load datasets
batting = pd.read_csv(batting_file)
bowling = pd.read_csv(bowling_file)

if batting.empty or bowling.empty:
    print("Error: Dataset is empty.")
    raise SystemExit

# NumPy batting analysis
runs = batting["Runs"].dropna().to_numpy()

print("\n===== NUMPY BATTING STATISTICS =====")

print("Total Runs:", np.sum(runs))
print("Average Runs:", round(np.mean(runs), 2))
print("Median Runs:", np.median(runs))
print("Highest Runs:", np.max(runs))
print("Lowest Runs:", np.min(runs))
print("Standard Deviation:", round(np.std(runs), 2))

# NumPy bowling analysis
economy = bowling["Economy"].dropna().to_numpy()

print("\n===== NUMPY BOWLING STATISTICS =====")

if len(economy) > 0:
    print("Average Economy:", round(np.mean(economy), 2))
    print("Best Economy:", round(np.min(economy), 2))
    print("Highest Economy:", round(np.max(economy), 2))
    print("Economy Standard Deviation:", round(np.std(economy), 2))
else:
    print("No valid bowling economy values found.")

# Save statistics
statistics = {
    "Statistic": [
        "Total Runs",
        "Average Runs",
        "Median Runs",
        "Highest Runs",
        "Lowest Runs",
        "Standard Deviation"
    ],
    "Value": [
        np.sum(runs),
        round(np.mean(runs), 2),
        np.median(runs),
        np.max(runs),
        np.min(runs),
        round(np.std(runs), 2)
    ]
}

statistics_df = pd.DataFrame(statistics)

statistics_df.to_csv(output_file, index=False)

print("\nNumPy Analysis Completed Successfully!")
print("Saved:", output_file)
