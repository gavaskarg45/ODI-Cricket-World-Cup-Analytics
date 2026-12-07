
import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "dataset/processed/cleaned_world_cup_matches.csv"
)

team_records = []

# Analyse each match
for _, match in df.iterrows():

    team_1 = match["Team_1"]
    team_2 = match["Team_2"]
    winner = match["Match_Winner"]

    for team, opponent in [
        (team_1, team_2),
        (team_2, team_1)
    ]:

        if pd.isna(team):
            continue

        if winner == team:
            result = "Win"
        elif winner == opponent:
            result = "Loss"
        else:
            result = "No_Result"

        team_records.append({
            "Team": team,
            "Result": result
        })

# Convert into DataFrame
team_df = pd.DataFrame(team_records)

# Calculate team performance
team_summary = team_df.groupby("Team").agg(
    Matches=("Result", "count"),
    Wins=("Result", lambda x: (x == "Win").sum()),
    Losses=("Result", lambda x: (x == "Loss").sum()),
    No_Result=("Result", lambda x: (x == "No_Result").sum())
).reset_index()

# Calculate win percentage
team_summary["Win_Percentage"] = (
    team_summary["Wins"] /
    team_summary["Matches"] * 100
).round(2)

# Sort by wins
team_summary = team_summary.sort_values(
    by="Wins",
    ascending=False
)

# Display results
print("\n===== ODI WORLD CUP TEAM PERFORMANCE =====")
print(team_summary.to_string(index=False))

# Save report
team_summary.to_csv(
    "dataset/processed/team_performance.csv",
    index=False
)

print("\nTeam Performance Analysis Completed!")
