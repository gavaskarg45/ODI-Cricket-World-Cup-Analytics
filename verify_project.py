
import os
import pandas as pd

folder = "dataset/processed"

required_files = [
    "world_cup_matches.csv",
    "cleaned_world_cup_matches.csv",
    "team_performance.csv",
    "batting_analysis.csv",
    "bowling_analysis.csv",
    "innings_analysis.csv",
    "match_results_analysis.csv",
    "tournament_analysis.csv",
    "top_10_run_scorers.csv",
    "top_10_batting_averages.csv",
    "top_10_wicket_takers.csv",
    "top_10_economical_bowlers.csv",
    "numpy_statistics.csv",
    "final_project_report.csv"
]

print("\n===== PROJECT VERIFICATION =====")

all_success = True

for filename in required_files:

    path = os.path.join(folder, filename)

    if os.path.exists(path):

        try:
            df = pd.read_csv(path)

            print(
                "[OK] ",
                filename,
                "| Rows:",
                len(df),
                "| Columns:",
                len(df.columns)
            )

        except Exception as error:
            print("[ERROR]", filename, error)
            all_success = False

    else:
        print("[MISSING]", filename)
        all_success = False

print("\n================================")

if all_success:
    print("ALL REQUIRED FILES VERIFIED!")
else:
    print("SOME FILES ARE MISSING OR HAVE ERRORS.")

print("================================")
