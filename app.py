
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="ODI Cricket World Cup Analytics",
    page_icon="🏏",
    layout="wide"
)

DATA = "dataset/processed"
GRAPHS = "graphs"

st.title("🏏 ODI Cricket World Cup Analytics")
st.subheader("Men's ODI World Cups | 2003–2023")
st.write("Explore team performance, batting, bowling and tournament statistics.")

def load_csv(filename):
    path = os.path.join(DATA, filename)
    if os.path.exists(path):
        return pd.read_csv(path)
    return None

# Sidebar
page = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Dashboard",
        "Team Analysis",
        "Batting Analysis",
        "Bowling Analysis",
        "Tournament Analysis"
    ]
)

if page == "Dashboard":
    matches = load_csv("cleaned_world_cup_matches.csv")
    batting = load_csv("top_10_run_scorers.csv")
    bowling = load_csv("top_10_wicket_takers.csv")
    tournament = load_csv("tournament_analysis.csv")

    st.header("Project Overview")

    if matches is not None:
        st.metric("Total Matches", len(matches))
    if batting is not None and "Runs" in batting.columns:
        st.metric("Top Scorer", batting.iloc[0]["Batter"])
    if bowling is not None and "Wickets" in bowling.columns:
        st.metric("Top Wicket Taker", bowling.iloc[0]["Bowler"])

    st.header("Project Graphs")

    graph_files = [
        ("Team Performance", "team_performance.png"),
        ("Top Run Scorers", "top_run_scorers.png"),
        ("Top Wicket Takers", "top_wicket_takers.png"),
        ("Tournament Runs", "tournament_runs.png")
    ]

    for title, filename in graph_files:
        path = os.path.join(GRAPHS, filename)
        if os.path.exists(path) and os.path.getsize(path) > 0:
            st.subheader(title)
            st.image(path, use_container_width=True)
        else:
            st.warning(f"Graph not found: {filename}")

elif page == "Team Analysis":
    df = load_csv("team_performance.csv")
    st.header("Team Performance Analysis")
    if df is not None:
        st.dataframe(df, use_container_width=True)
        if "Wins" in df.columns and "Team" in df.columns:
            st.bar_chart(df.set_index("Team")["Wins"])
    else:
        st.error("Team performance CSV not found.")

elif page == "Batting Analysis":
    df = load_csv("top_10_run_scorers.csv")
    st.header("Top 10 Run Scorers")
    if df is not None:
        st.dataframe(df, use_container_width=True)
        if "Batter" in df.columns and "Runs" in df.columns:
            st.bar_chart(df.set_index("Batter")["Runs"])
    else:
        st.error("Batting CSV not found.")

elif page == "Bowling Analysis":
    df = load_csv("top_10_wicket_takers.csv")
    st.header("Top 10 Wicket Takers")
    if df is not None:
        st.dataframe(df, use_container_width=True)
        if "Bowler" in df.columns and "Wickets" in df.columns:
            st.bar_chart(df.set_index("Bowler")["Wickets"])
    else:
        st.error("Bowling CSV not found.")

elif page == "Tournament Analysis":
    df = load_csv("tournament_analysis.csv")
    st.header("Tournament Analysis")
    if df is not None:
        st.dataframe(df, use_container_width=True)
        if "Year" in df.columns and "Total_Runs" in df.columns:
            st.line_chart(df.set_index("Year")["Total_Runs"])
    else:
        st.error("Tournament CSV not found.")

st.sidebar.markdown("---")
st.sidebar.write("Built with Python, Pandas, NumPy and Streamlit")
