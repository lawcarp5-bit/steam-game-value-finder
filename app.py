import streamlit as st
import pandas as pd

st.title("PlayWise")
st.write("Find the best Steam games for your interests and budget.")

games = pd.read_csv("steam_games.csv")

def best_action_games():
    action = games[games["genres"].str.contains("Action", na=False)]
    return action.sort_values("pct_pos_total", ascending=False)

def best_value_games():
    paid = games[games["price"] > 0].copy()
    paid["value"] = paid["avg_playtime_hours"] / paid["price"]
    return paid.sort_values("value", ascending=False)

def best_strategy_games():
    strategy = games[games["genres"].str.contains("Strategy", na=False)]
    return strategy.sort_values("pct_pos_total", ascending=False)

choice = st.selectbox(
    "What are you looking for?",
    [
        "Highest-rated action games",
        "Most gameplay per dollar",
        "Highest-rated strategy games"
    ]
)

if choice == "Highest-rated action games":
    results = best_action_games()[["name", "pct_pos_total"]]

elif choice == "Most gameplay per dollar":
    results = best_value_games()[["name", "price", "avg_playtime_hours", "value"]]

else:
    results = best_strategy_games()[["name", "pct_pos_total"]]

st.subheader("Top 10 Games")
st.dataframe(results.head(10), hide_index=True)

st.subheader("Top Recommendation")
st.success(results.iloc[0]["name"])

st.caption("Results are based on the March 2025 Steam dataset.")
