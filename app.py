# =========================
# IMPORTS
# =========================

import pandas as pd
import streamlit as st

# =========================
# PAGE TITLE
# =========================

st.title("Philadelphia 76ers Payroll Dashboard")


# =========================
# LOAD DATA
# =========================

df = pd.read_csv("philadelphia_76ers_players.csv")


# =========================
# PLAYER FILTER
# =========================

selected_player = st.selectbox(
    "Select a Player",
    df["Name"].unique()
)

filtered_df = df[df["Name"] == selected_player]

st.dataframe(filtered_df)

# =========================
# PLAYER KPIs
# =========================

player_salary = filtered_df["Salary"].iloc[0]

st.metric(
    label="Player Salary",
    value=f"${player_salary:,.0f}"
)
player_age = filtered_df["Age"].iloc[0]

st.metric(
    label="Player Age",
    value=player_age
)
# =========================
# CHARTS
# =========================


salary_chart = df.sort_values(
    "Salary",
    ascending=False
).set_index("Name")["Salary"]

st.subheader("Salary by Player")
st.bar_chart(salary_chart, sort=False)


age_chart = df.set_index("Name")["Age"]

st.subheader("Age by Player")
st.bar_chart(age_chart)



salary_by_age = df.groupby("Age")["Salary"].mean()

st.subheader("Average Salary by Age")
st.bar_chart(salary_by_age)

# =========================
# DATA DISPLAY
# =========================
st.subheader("Player Data")
st.dataframe(df)
