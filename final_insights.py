
import os
import pandas as pd

folder = "dataset/processed"

files = {
    "matches": "cleaned_world_cup_matches.csv",
    "batting": "batting_analysis.csv",
    "bowling": "bowling_analysis.csv",
    "innings": "innings_analysis.csv",
    "tournament": "tournament_analysis.csv"
}

# Check required files
for name, filename in files.items():
    path = os.path.join(folder, filename)

    if not os.path.exists(path):
        print("Missing file:", filename)
        print("Run the previous analysis scripts first.")
        raise SystemExit

# Load datasets
matches = pd.read_csv(os.path.join(folder, files["matches"]))
batting = pd.read_csv(os.path.join(folder, files["batting"]))
bowling = pd.read_csv(os.path.join(folder, files["bowling"]))
innings = pd.read_csv(os.path.join(folder, files["innings"]))
tournament = pd.read_csv(os.path.join(folder, files["tournament"]))

# Check empty datasets
if any(df.empty for df in [matches, batting, bowling, innings]):
    print("Error: One or more datasets are empty.")
    raise SystemExit

print("\n====================================")
print(" ODI WORLD CUP ANALYTICS REPORT")
print("        2003 - 2023")
print("====================================")

# Match information
print("\n===== MATCH INSIGHTS =====")

print("Total Matches:", len(matches))
print(
    "Total Teams:",
    len(set(matches["Team_1"].dropna()) |
        set(matches["Team_2"].dropna()))
)

# Top batsman
top_batsman = batting.sort_values(
    "Runs", ascending=False
).iloc[0]

print("\n===== BATTING INSIGHTS =====")
print("Top Run Scorer:", top_batsman["Batter"])
print("Total Runs:", top_batsman["Runs"])

# Top bowler
top_bowler = bowling.sort_values(
    "Wickets", ascending=False
).iloc[0]

print("\n===== BOWLING INSIGHTS =====")
print("Top Wicket Taker:", top_bowler["Bowler"])
print("Total Wickets:", top_bowler["Wickets"])

# Highest innings score
highest_score = innings.sort_values(
    "Total_Runs", ascending=False
).iloc[0]

print("\n===== HIGHEST TEAM SCORE =====")
print("Team:", highest_score["Batting_Team"])
print("Runs:", highest_score["Total_Runs"])
print("Match ID:", highest_score["Match_ID"])

# Tournament insights
print("\n===== TOURNAMENT INSIGHTS =====")
print(tournament.to_string(index=False))

# Overall statistics
print("\n===== OVERALL STATISTICS =====")
print("Total Runs:", batting["Runs"].sum())
print("Total Wickets:", bowling["Wickets"].sum())
print("Number of Batters:", batting["Batter"].nunique())
print("Number of Bowlers:", bowling["Bowler"].nunique())

# Create final report
report = pd.DataFrame({
    "Metric": [
        "Total Matches",
        "Total Teams",
        "Top Run Scorer",
        "Top Scorer Runs",
        "Top Wicket Taker",
        "Top Bowler Wickets",
        "Highest Team Score",
        "Highest Scoring Team",
        "Total Batting Runs",
        "Total Bowling Wickets"
    ],
    "Value": [
        len(matches),
        len(set(matches["Team_1"].dropna()) |
            set(matches["Team_2"].dropna())),
        top_batsman["Batter"],
        top_batsman["Runs"],
        top_bowler["Bowler"],
        top_bowler["Wickets"],
        highest_score["Total_Runs"],
        highest_score["Batting_Team"],
        batting["Runs"].sum(),
        bowling["Wickets"].sum()
    ]
})

report.to_csv(
    os.path.join(folder, "final_project_report.csv"),
    index=False
)

print("\n====================================")
print(" FINAL REPORT CREATED SUCCESSFULLY")
print("====================================")
print("File: dataset/processed/final_project_report.csv")
