
import os
import pandas as pd

batting_file = "dataset/processed/batting_analysis.csv"
bowling_file = "dataset/processed/bowling_analysis.csv"

output_path = "dataset/processed"
os.makedirs(output_path, exist_ok=True)

# Check input files
if not os.path.exists(batting_file):
    print("Error: batting_analysis.csv not found.")
    print("Run batting_analysis.py first.")
    raise SystemExit

if not os.path.exists(bowling_file):
    print("Error: bowling_analysis.csv not found.")
    print("Run bowling_analysis.py first.")
    raise SystemExit

# Load datasets
batting = pd.read_csv(batting_file)
bowling = pd.read_csv(bowling_file)

if batting.empty or bowling.empty:
    print("Error: One or both datasets are empty.")
    raise SystemExit

# TOP 10 RUN SCORERS
top_runs = batting.sort_values(
    by="Runs",
    ascending=False
).head(10)

print("\n===== TOP 10 RUN SCORERS =====")
print(top_runs.to_string(index=False))

# TOP 10 BATTING AVERAGES
top_average = batting[
    batting["Dismissals"] >= 5
].sort_values(
    by="Average",
    ascending=False
).head(10)

print("\n===== TOP 10 BATTING AVERAGES =====")
print(top_average.to_string(index=False))

# TOP 10 WICKET TAKERS
top_wickets = bowling.sort_values(
    by="Wickets",
    ascending=False
).head(10)

print("\n===== TOP 10 WICKET TAKERS =====")
print(top_wickets.to_string(index=False))

# TOP 10 ECONOMICAL BOWLERS
top_economy = bowling[
    bowling["Legal_Balls"] >= 60
].sort_values(
    by="Economy",
    ascending=True
).head(10)

print("\n===== TOP 10 ECONOMICAL BOWLERS =====")
print(top_economy.to_string(index=False))

# Save results
top_runs.to_csv(
    output_path + "/top_10_run_scorers.csv",
    index=False
)

top_average.to_csv(
    output_path + "/top_10_batting_averages.csv",
    index=False
)

top_wickets.to_csv(
    output_path + "/top_10_wicket_takers.csv",
    index=False
)

top_economy.to_csv(
    output_path + "/top_10_economical_bowlers.csv",
    index=False
)

print("\nPlayer Comparison Completed Successfully!")
print("Four CSV files saved in dataset/processed/")
