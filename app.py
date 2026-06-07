import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Netflix AI Dashboard")

df = pd.read_csv("netflix_titles.csv")

# Data Cleaning
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Unknown")

# Dataset Overview
st.header("Dataset Overview")
st.write(df.head())
st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

# KPIs
total_titles = len(df)
movies = len(df[df["type"] == "Movie"])
tvshows = len(df[df["type"] == "TV Show"])
countries = df["country"].nunique()

st.header("Key Metrics")
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Titles", total_titles)
c2.metric("Movies", movies)
c3.metric("TV Shows", tvshows)
c4.metric("Countries", countries)

# Filters
country = st.sidebar.selectbox(
    "Country",
    ["All"] + sorted(df["country"].unique().tolist())
)

content_type = st.sidebar.selectbox(
    "Type",
    ["All", "Movie", "TV Show"]
)

filtered_df = df.copy()

if country != "All":
    filtered_df = filtered_df[filtered_df["country"] == country]

if content_type != "All":
    filtered_df = filtered_df[filtered_df["type"] == content_type]

# Visualization 1
fig1 = px.pie(filtered_df, names="type",
              title="Movies vs TV Shows")
st.plotly_chart(fig1)

# Visualization 2
country_count = filtered_df["country"].value_counts().head(10)

fig2 = px.bar(
    x=country_count.index,
    y=country_count.values,
    title="Top 10 Countries"
)

st.plotly_chart(fig2)

# Visualization 3
filtered_df["year_added"] = pd.to_datetime(
    filtered_df["date_added"],
    errors="coerce"
).dt.year

year_data = filtered_df["year_added"].value_counts().sort_index()

fig3 = px.line(
    x=year_data.index,
    y=year_data.values,
    title="Content Added Over Years"
)

st.plotly_chart(fig3)

# Visualization 4
rating_data = filtered_df["rating"].value_counts().head(10)

fig4 = px.bar(
    x=rating_data.index,
    y=rating_data.values,
    title="Top Ratings"
)

st.plotly_chart(fig4)

# Visualization 5
fig5 = px.histogram(
    filtered_df,
    x="release_year",
    title="Release Year Distribution"
)

st.plotly_chart(fig5)