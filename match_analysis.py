
import os
import json
import pandas as pd

data_path = "dataset/raw"
output_path = "dataset/processed"

os.makedirs(output_path, exist_ok=True)

innings_records = []
match_records = []

# Find JSON files recursively
json_files = []

for root, folders, files in os.walk(data_path):
    for file in files:
        if file.lower().endswith(".json"):
            json_files.append(os.path.join(root, file))

print("Total JSON files found:", len(json_files))

# Process each match
for file_path in json_files:

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        info = data.get("info", {})

        if info.get("match_type") != "ODI":
            continue

        if info.get("gender", "").lower() != "male":
            continue

        tournament = info.get("event", {}).get("name", "")

        if "world cup" not in tournament.lower():
            continue

        match_id = os.path.splitext(
            os.path.basename(file_path)
        )[0]

        outcome = info.get("outcome", {})
        toss = info.get("toss", {})

        # Match-level information
        match_records.append({
            "Match_ID": match_id,
            "Date": info.get("dates", [None])[0],
            "Team_1": info.get("teams", [None, None])[0],
            "Team_2": info.get("teams", [None, None])[1],
            "Toss_Winner": toss.get("winner"),
            "Toss_Decision": toss.get("decision"),
            "Match_Winner": outcome.get("winner"),
            "Win_By_Runs": outcome.get("by", {}).get("runs", 0),
            "Win_By_Wickets": outcome.get("by", {}).get("wickets", 0),
            "Venue": info.get("venue"),
            "Tournament": tournament
        })

        # Innings-level information
        for innings_number, innings in enumerate(
            data.get("innings", []), start=1
        ):

            total_runs = 0
            total_wickets = 0
            legal_balls = 0

            for over in innings.get("overs", []):

                for delivery in over.get("deliveries", []):

                    runs = delivery.get("runs", {})
                    extras = delivery.get("extras", {})

                    total_runs += runs.get("total", 0)

                    # Count legal deliveries
                    if "wides" not in extras and "noballs" not in extras:
                        legal_balls += 1

                    # Count wickets except retired hurt
                    for wicket in delivery.get("wickets", []):
                        if wicket.get("kind") != "retired hurt":
                            total_wickets += 1

            overs = (
                str(legal_balls // 6)
                + "."
                + str(legal_balls % 6)
            )

            innings_records.append({
                "Match_ID": match_id,
                "Innings": innings_number,
                "Batting_Team": innings.get("team"),
                "Total_Runs": total_runs,
                "Total_Wickets": total_wickets,
                "Legal_Balls": legal_balls,
                "Overs": overs
            })

    except (json.JSONDecodeError, OSError) as error:
        print("Error reading:", file_path, error)

# Convert to DataFrames
innings_df = pd.DataFrame(innings_records)
matches_df = pd.DataFrame(match_records)

# Display innings analysis
print("\n===== INNINGS ANALYSIS =====")

if not innings_df.empty:
    print(innings_df.head(10).to_string(index=False))
else:
    print("No innings records found.")

# Display match analysis
print("\n===== MATCH RESULTS =====")

if not matches_df.empty:
    print(matches_df.head(10).to_string(index=False))
else:
    print("No match records found.")

# Save results
innings_df.to_csv(
    "dataset/processed/innings_analysis.csv",
    index=False
)

matches_df.to_csv(
    "dataset/processed/match_results_analysis.csv",
    index=False
)

print("\nMatch Analysis Completed Successfully!")
print("Created innings_analysis.csv")
print("Created match_results_analysis.csv")
