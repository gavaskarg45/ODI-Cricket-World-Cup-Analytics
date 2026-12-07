
import pandas as pd
import os

input_file = "dataset/processed/cleaned_world_cup_matches.csv"
output_file = "dataset/processed/tournament_analysis.csv"

if not os.path.exists(input_file):
    print("Error: Cleaned matches CSV not found.")
    print("Run data_cleaning.py first.")
    raise SystemExit

df = pd.read_csv(input_file)

if df.empty:
    print("No match records found.")
    raise SystemExit

# Convert date and identify tournament year
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Year"] = df["Date"].dt.year

# Group matches by year
summary = df.groupby("Year").agg(
    Total_Matches=("Match_ID", "count"),
    Teams=("Team_1", "nunique"),
    Venues=("Venue", "nunique")
).reset_index()

# Load innings data for runs and wickets
innings_file = "dataset/processed/innings_analysis.csv"

if not os.path.exists(innings_file):
    print("Error: innings_analysis.csv not found.")
    print("Run match_analysis.py first.")
    raise SystemExit

innings = pd.read_csv(innings_file)

match_years = df[["Match_ID", "Year"]].drop_duplicates()

innings = innings.merge(match_years, on="Match_ID", how="left")

innings_summary = innings.groupby("Year").agg(
    Total_Runs=("Total_Runs", "sum"),
    Total_Wickets=("Total_Wickets", "sum"),
    Highest_Team_Score=("Total_Runs", "max")
).reset_index()

summary = summary.merge(innings_summary, on="Year", how="left")

summary["Average_Runs_Per_Match"] = (
    summary["Total_Runs"] / summary["Total_Matches"]
).round(2)

print("\n===== ODI WORLD CUP TOURNAMENT ANALYSIS =====")
print(summary.to_string(index=False))

summary.to_csv(output_file, index=False)

print("\nTournament Analysis Completed!")
print("Saved:", output_file)
