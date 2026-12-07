
import os
import json
import pandas as pd

# ==========================================
# ODI CRICKET WORLD CUP DATA ANALYSIS
# 2003 - 2023
# ==========================================

print("=" * 55)
print(" ODI CRICKET WORLD CUP DATA ANALYSIS ")
print("=" * 55)

# Step 1: Define dataset paths

data_path = "dataset/raw"
output_path = "dataset/processed"

# Step 2: Create processed folder if not available

os.makedirs(output_path, exist_ok=True)

# Step 3: Find all JSON files recursively

json_files = []

for root, folders, files in os.walk(data_path):
    for file in files:
        if file.lower().endswith(".json"):
            json_files.append(os.path.join(root, file))

print("\nTotal JSON files found:", len(json_files))

# Step 4: Check dataset availability

if len(json_files) == 0:
    print("\nERROR: No JSON files found!")
    print("Please check your dataset/raw folder.")
    raise SystemExit

# Step 5: Create an empty list

match_records = []

# Step 6: Read each JSON file

for file_path in json_files:

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            match_data = json.load(file)

        info = match_data.get("info", {})

        # Extract tournament information

        event = info.get("event", {})
        tournament = event.get("name", "Unknown")

        # Check men's ODI World Cup data

        match_type = info.get("match_type", "")
        gender = info.get("gender", "")

        if match_type != "ODI":
            continue

        if gender.lower() != "male":
            continue

        if "world cup" not in tournament.lower():
            continue

        # Extract match details

        teams = info.get("teams", [])

        if len(teams) < 2:
            continue

        team_1 = teams[0]
        team_2 = teams[1]

        dates = info.get("dates", [])
        match_date = dates[0] if dates else None

        toss = info.get("toss", {})
        outcome = info.get("outcome", {})

        toss_winner = toss.get("winner")
        toss_decision = toss.get("decision")

        match_winner = outcome.get("winner")

        # Extract winning margin

        win_by_runs = outcome.get("by", {}).get("runs", 0)
        win_by_wickets = outcome.get("by", {}).get("wickets", 0)

        # Extract player of the match

        player_of_match = info.get("player_of_match", [])

        if player_of_match:
            player_of_match = ", ".join(player_of_match)
        else:
            player_of_match = "Not Available"

        # Extract venue and city

        venue = info.get("venue", "Unknown")
        city = info.get("city", "Unknown")

        # Extract tournament stage

        stage = event.get("stage", "Unknown")

        # Extract match number

        match_number = event.get("match_number", "Unknown")

        # Extract match ID from filename

        match_id = os.path.splitext(
            os.path.basename(file_path)
        )[0]

        # Store match information

        match_records.append({
            "Match_ID": match_id,
            "Date": match_date,
            "Year": match_date[:4] if match_date else None,
            "Team_1": team_1,
            "Team_2": team_2,
            "Venue": venue,
            "City": city,
            "Toss_Winner": toss_winner,
            "Toss_Decision": toss_decision,
            "Match_Winner": match_winner,
            "Win_By_Runs": win_by_runs,
            "Win_By_Wickets": win_by_wickets,
            "Player_of_Match": player_of_match,
            "Match_Type": match_type,
            "Total_Overs": info.get("overs"),
            "Tournament": tournament,
            "Stage": stage,
            "Match_Number": match_number
        })

    except (json.JSONDecodeError, OSError, TypeError) as error:
        print("Error reading file:", file_path)
        print("Reason:", error)

# Step 7: Convert records into Pandas DataFrame

df = pd.DataFrame(match_records)

# Step 8: Check whether records were extracted

if df.empty:
    print("\nNo matching Men's ODI World Cup records found.")
    print("Check your downloaded dataset.")
    raise SystemExit

# Step 9: Display dataset information

print("\nDATASET LOADED SUCCESSFULLY!")

print("\nTotal World Cup Matches:", len(df))

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nFirst 10 Match Records:")
print(df.head(10).to_string(index=False))

# Step 10: Display missing values

print("\nMissing Values:")
print(df.isnull().sum())

# Step 11: Save match dataset

output_file = os.path.join(
    output_path,
    "world_cup_matches.csv"
)

df.to_csv(output_file, index=False)

print("\nCSV FILE SAVED SUCCESSFULLY!")

print("File Location:", output_file)

print("\n" + "=" * 55)
print(" ODI WORLD CUP DATA LOADING COMPLETED ")
print("=" * 55)
