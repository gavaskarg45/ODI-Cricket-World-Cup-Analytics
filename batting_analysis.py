
import os
import json
import pandas as pd

data_path = "dataset/raw"
output_path = "dataset/processed"

os.makedirs(output_path, exist_ok=True)

batting_records = {}

# Find JSON files recursively
json_files = []

for root, folders, files in os.walk(data_path):
    for file in files:
        if file.lower().endswith(".json"):
            json_files.append(os.path.join(root, file))

print("Total JSON files:", len(json_files))

# Process each match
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

                    batter = delivery.get("batter")
                    runs = delivery.get("runs", {})

                    batter_runs = runs.get("batter", 0)
                    extras = delivery.get("extras", {})

                    # Create player record
                    if batter not in batting_records:

                        batting_records[batter] = {
                            "Batter": batter,
                            "Runs": 0,
                            "Balls_Faced": 0,
                            "Fours": 0,
                            "Sixes": 0,
                            "Dismissals": 0
                        }

                    # Add runs
                    batting_records[batter]["Runs"] += batter_runs

                    # Count balls faced (wides are excluded)
                    if "wides" not in extras:
                        batting_records[batter]["Balls_Faced"] += 1

                    # Count boundaries
                    if batter_runs == 4:
                        batting_records[batter]["Fours"] += 1

                    elif batter_runs == 6:
                        batting_records[batter]["Sixes"] += 1

                    # Count dismissals
                    for wicket in delivery.get("wickets", []):

                        dismissed_player = wicket.get("player_out")

                        if dismissed_player == batter:
                            batting_records[batter]["Dismissals"] += 1

    except (json.JSONDecodeError, OSError) as error:
        print("Error reading:", file_path, error)

# Convert to DataFrame
df = pd.DataFrame(list(batting_records.values()))

# Calculate batting average
df["Average"] = (
    df["Runs"] / df["Dismissals"].replace(0, float("nan"))
)

# Calculate strike rate
df["Strike_Rate"] = (
    df["Runs"] / df["Balls_Faced"].replace(0, float("nan")) * 100
).round(2)

# Sort by runs
df = df.sort_values(
    by="Runs",
    ascending=False
)

# Display top 10 batters
print("\n===== TOP 10 BATTERS =====")

print(
    df.head(10).to_string(index=False)
)

# Save report
df.to_csv(
    "dataset/processed/batting_analysis.csv",
    index=False
)

print("\nBatting Analysis Completed Successfully!")
print("Saved: dataset/processed/batting_analysis.csv")
