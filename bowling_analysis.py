
import os
import json
import pandas as pd

data_path = "dataset/raw"
output_path = "dataset/processed"

os.makedirs(output_path, exist_ok=True)

bowling_records = {}

# Find JSON files recursively
json_files = []

for root, folders, files in os.walk(data_path):
    for file in files:
        if file.lower().endswith(".json"):
            json_files.append(os.path.join(root, file))

print("Total JSON files:", len(json_files))

# Wickets not credited to the bowler
not_bowler_wickets = {
    "run out",
    "retired hurt",
    "retired out",
    "obstructing the field",
    "hit the ball twice",
    "timed out"
}

# Process JSON files
for file_path in json_files:

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            match_data = json.load(file)

        info = match_data.get("info", {})

        if info.get("match_type") != "ODI":
            continue

        if info.get("gender", "").lower() != "male":
            continue

        tournament = info.get("event", {}).get("name", "")

        if "world cup" not in tournament.lower():
            continue

        for innings in match_data.get("innings", []):

            for over in innings.get("overs", []):

                for delivery in over.get("deliveries", []):

                    bowler = delivery.get("bowler")
                    runs = delivery.get("runs", {})
                    extras = delivery.get("extras", {})

                    if bowler is None:
                        continue

                    if bowler not in bowling_records:

                        bowling_records[bowler] = {
                            "Bowler": bowler,
                            "Wickets": 0,
                            "Runs_Conceded": 0,
                            "Legal_Balls": 0,
                            "Matches": set()
                        }

                    record = bowling_records[bowler]

                    record["Matches"].add(
                        os.path.basename(file_path)
                    )

                    # Runs conceded by bowler
                    record["Runs_Conceded"] += (
                        runs.get("batter", 0)
                        + extras.get("wides", 0)
                        + extras.get("noballs", 0)
                    )

                    # Count legal deliveries
                    if "wides" not in extras and "noballs" not in extras:
                        record["Legal_Balls"] += 1

                    # Count wickets credited to bowler
                    for wicket in delivery.get("wickets", []):

                        dismissal = wicket.get("kind", "").lower()

                        if dismissal not in not_bowler_wickets:
                            record["Wickets"] += 1

    except (json.JSONDecodeError, OSError) as error:
        print("Error reading:", file_path, error)

# Convert records into a list
results = []

for record in bowling_records.values():

    wickets = record["Wickets"]
    runs = record["Runs_Conceded"]
    balls = record["Legal_Balls"]

    overs = balls / 6

    average = runs / wickets if wickets > 0 else float("nan")

    economy = (
        runs / overs if overs > 0 else float("nan")
    )

    strike_rate = (
        balls / wickets if wickets > 0 else float("nan")
    )

    results.append({
        "Bowler": record["Bowler"],
        "Matches": len(record["Matches"]),
        "Wickets": wickets,
        "Runs_Conceded": runs,
        "Legal_Balls": balls,
        "Overs": round(overs, 2),
        "Bowling_Average": round(average, 2),
        "Economy": round(economy, 2),
        "Strike_Rate": round(strike_rate, 2)
    })

# Create DataFrame
df = pd.DataFrame(results)

# Sort by wickets
df = df.sort_values(
    by="Wickets",
    ascending=False
)

# Display top 10 bowlers
print("\n===== TOP 10 BOWLERS =====")

print(df.head(10).to_string(index=False))

# Save bowling analysis
df.to_csv(
    "dataset/processed/bowling_analysis.csv",
    index=False
)

print("\nBowling Analysis Completed Successfully!")
print("Saved: dataset/processed/bowling_analysis.csv")
