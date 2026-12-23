from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Netflix Content Analysis")

@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "netflix_cleaned.csv")

df = load()
choice = st.selectbox("Content type", ["All", "Movie", "TV Show"])
if choice != "All":
    df = df[df["type"] == choice]

st.metric("Total titles", len(df))

st.subheader("Movies vs TV Shows")
st.bar_chart(df["type"].value_counts())

st.subheader("Top 10 countries")
st.bar_chart(df.loc[df["country"] != "Unknown", "country"].value_counts().head(10),
             horizontal=True, sort=False)

st.subheader("Titles by release year (2000 onwards)")
years = df.loc[df["release_year"] >= 2000, "release_year"].value_counts().sort_index()
st.line_chart(years)
st.caption("2021 data is incomplete: the last title was added on 25 Sep 2021.")
