# ==========================================
# Spotify Songs Analytics Dashboard
# Part 1 - Imports, Styling & Filters
# ==========================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Spotify Analytics Dashboard",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

body{
background-color:#0E1117;
}

.main{
background-color:#0E1117;
}

h1,h2,h3,h4{
color:#1DB954;
font-family:Arial;
}

.metric-card{
background:#181818;
padding:18px;
border-radius:15px;
box-shadow:0px 0px 10px rgba(0,0,0,0.4);
text-align:center;
border:1px solid #1DB954;
}

div[data-testid="metric-container"]{
background:#181818;
padding:18px;
border-radius:15px;
border:1px solid #1DB954;
}

.sidebar .sidebar-content{
background:#181818;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Dataset
# -----------------------------

@st.cache_data
def load_data():

    df=pd.read_csv("Spotify_final_dataset.csv")

    return df

df=load_data()

# -----------------------------
# Dashboard Title
# -----------------------------

st.title("🎵 Spotify Songs Analytics Dashboard")

st.markdown(
"""
Interactive Exploratory Data Analysis of Spotify Songs Dataset
"""
)

st.write("---")

# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.image(
"https://storage.googleapis.com/pr-newsroom-wp/1/2018/11/Spotify_Logo_CMYK_Green.png",
width=180
)

st.sidebar.title("Filters")

# -----------------------------
# Artist Filter
# -----------------------------

artist=st.sidebar.multiselect(

"Select Artist",

options=sorted(df["artists"].unique())

)

# -----------------------------
# Genre Filter
# -----------------------------

genre=st.sidebar.multiselect(

"Select Genre",

options=sorted(df["track_genre"].unique())

)

# -----------------------------
# Explicit Filter
# -----------------------------

explicit=st.sidebar.selectbox(

"Explicit",

["All",True,False]

)

# -----------------------------
# Popularity Slider
# -----------------------------

popularity=st.sidebar.slider(

"Popularity",

0,

100,

(0,100)

)

# -----------------------------
# Search Song
# -----------------------------

search_song=st.sidebar.text_input(

"Search Song"

)

# -----------------------------
# Apply Filters
# -----------------------------

filtered=df.copy()

if artist:

    filtered=filtered[
        filtered["artists"].isin(artist)
    ]

if genre:

    filtered=filtered[
        filtered["track_genre"].isin(genre)
    ]

if explicit!="All":

    filtered=filtered[
        filtered["explicit"]==explicit
    ]

filtered=filtered[
(filtered["popularity"]>=popularity[0])&
(filtered["popularity"]<=popularity[1])
]

if search_song!="":

    filtered=filtered[
filtered["track_name"].str.contains(
search_song,
case=False,
na=False
)
]

# -----------------------------
# KPI Cards
# -----------------------------

c1,c2,c3,c4,c5,c6=st.columns(6)

c1.metric(
"🎵 Songs",
len(filtered)
)

c2.metric(
"👨‍🎤 Artists",
filtered["artists"].nunique()
)

c3.metric(
"💿 Albums",
filtered["album_name"].nunique()
)

c4.metric(
"⭐ Avg Popularity",
round(filtered["popularity"].mean(),2)
)

c5.metric(
"❤️ Avg Danceability",
round(filtered["danceability"].mean(),2)
)

c6.metric(
"⚡ Avg Energy",
round(filtered["energy"].mean(),2)
)

st.write("---")

# -----------------------------
# Dataset Preview
# -----------------------------

st.subheader("Dataset Preview")

st.dataframe(
filtered,
use_container_width=True
)

# ==========================================
# PART 2 - Interactive Charts
# ==========================================

st.write("---")
st.header("📊 Interactive Visualizations")

# ---------------------------------------------------
# Row 1 : Popularity Distribution & Top Artists
# ---------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("🎵 Popularity Distribution")

    fig = px.histogram(
        filtered,
        x="popularity",
        nbins=30,
        color_discrete_sequence=["#1DB954"]
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        xaxis_title="Popularity",
        yaxis_title="Count"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("🎤 Top 10 Artists")

    top_artist = (
        filtered["artists"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_artist.columns = ["Artist", "Songs"]

    fig = px.bar(
        top_artist,
        x="Songs",
        y="Artist",
        orientation="h",
        color="Songs",
        color_continuous_scale="Greens"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------
# Row 2 : Top Genres & Explicit Songs
# ---------------------------------------------------

col3, col4 = st.columns(2)

with col3:

    st.subheader("🎼 Top Genres")

    genre_df = (
        filtered["track_genre"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    genre_df.columns = ["Genre", "Songs"]

    fig = px.bar(
        genre_df,
        x="Genre",
        y="Songs",
        color="Songs",
        color_continuous_scale="Viridis"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:

    st.subheader("🥧 Explicit vs Non-Explicit")

    explicit_df = (
        filtered["explicit"]
        .value_counts()
        .reset_index()
    )

    explicit_df.columns = ["Explicit", "Count"]

    fig = px.pie(
        explicit_df,
        names="Explicit",
        values="Count",
        hole=0.45,
        color_discrete_sequence=px.colors.sequential.Greens
    )

    fig.update_layout(
        template="plotly_dark",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------
# Row 3 : Danceability & Energy
# ---------------------------------------------------

col5, col6 = st.columns(2)

with col5:

    st.subheader("❤️ Danceability vs Popularity")

    fig = px.scatter(
        filtered,
        x="danceability",
        y="popularity",
        color="track_genre",
        hover_data=["track_name", "artists"],
        opacity=0.7
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

with col6:

    st.subheader("⚡ Energy vs Popularity")

    fig = px.scatter(
        filtered,
        x="energy",
        y="popularity",
        color="track_genre",
        hover_data=["track_name", "artists"],
        opacity=0.7
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------
# Row 4 : Valence & Tempo
# ---------------------------------------------------

col7, col8 = st.columns(2)

with col7:

    st.subheader("😊 Valence vs Popularity")

    fig = px.scatter(
        filtered,
        x="valence",
        y="popularity",
        color="energy",
        color_continuous_scale="Turbo",
        hover_data=["track_name"]
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

with col8:

    st.subheader("🎧 Tempo Distribution")

    fig = px.histogram(
        filtered,
        x="tempo",
        nbins=35,
        color_discrete_sequence=["orange"]
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================
# PART 3 - Advanced Analytics
# ==========================================

st.write("---")
st.header("📈 Advanced Analytics")

# ---------------------------------------------------
# Correlation Heatmap
# ---------------------------------------------------

st.subheader("🔥 Correlation Heatmap")

numeric_df = filtered.select_dtypes(include=np.number)

corr = numeric_df.corr()

fig, ax = plt.subplots(figsize=(12,8))

sns.heatmap(
    corr,
    annot=True,
    cmap="RdYlGn",
    linewidths=0.5,
    ax=ax
)

st.pyplot(fig)

st.write("---")

# ---------------------------------------------------
# Audio Features Radar Chart
# ---------------------------------------------------

st.subheader("🎯 Average Audio Features")

features = [
    "danceability",
    "energy",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence"
]

avg = filtered[features].mean()

fig = go.Figure()

fig.add_trace(go.Scatterpolar(
    r=avg.values,
    theta=features,
    fill='toself',
    line_color="#1DB954"
))

fig.update_layout(
    template="plotly_dark",
    polar=dict(radialaxis=dict(visible=True)),
    height=500
)

st.plotly_chart(fig, use_container_width=True)

st.write("---")

# ---------------------------------------------------
# Boxplots
# ---------------------------------------------------

st.subheader("📦 Audio Feature Boxplots")

feature = st.selectbox(
    "Choose Audio Feature",
    features
)

fig = px.box(
    filtered,
    y=feature,
    color_discrete_sequence=["#1DB954"]
)

fig.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(fig, use_container_width=True)

st.write("---")

# ---------------------------------------------------
# Correlation with Popularity
# ---------------------------------------------------

st.subheader("⭐ Features Correlated with Popularity")

corr_popularity = corr["popularity"].sort_values(ascending=False)

corr_df = corr_popularity.reset_index()

corr_df.columns = ["Feature","Correlation"]

fig = px.bar(
    corr_df,
    x="Feature",
    y="Correlation",
    color="Correlation",
    color_continuous_scale="RdYlGn"
)

fig.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(fig, use_container_width=True)

st.write("---")

# ---------------------------------------------------
# Top 20 Popular Songs
# ---------------------------------------------------

st.subheader("🏆 Top 20 Popular Songs")

top20 = filtered.sort_values(
    "popularity",
    ascending=False
)[[
    "track_name",
    "artists",
    "album_name",
    "track_genre",
    "popularity"
]].head(20)

st.dataframe(
    top20,
    use_container_width=True
)

st.write("---")

# ---------------------------------------------------
# Download Filtered Dataset
# ---------------------------------------------------

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv,
    file_name="spotify_filtered.csv",
    mime="text/csv"
)

st.write("---")

# ---------------------------------------------------
# Dataset Statistics
# ---------------------------------------------------

st.subheader("📊 Dataset Statistics")

col1,col2 = st.columns(2)

with col1:

    st.write(filtered.describe())

with col2:

    st.write(filtered[features].describe())

st.write("---")

# ---------------------------------------------------
# Audio Feature Means
# ---------------------------------------------------

st.subheader("🎵 Average Audio Features")

avg_df = pd.DataFrame({
    "Feature":features,
    "Average":avg.values
})

fig = px.bar(
    avg_df,
    x="Feature",
    y="Average",
    color="Average",
    color_continuous_scale="Greens"
)

fig.update_layout(
    template="plotly_dark",
    height=450
)

st.plotly_chart(fig,use_container_width=True)

st.write("---")

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.markdown(
"""
---
### 🎵 Spotify Analytics Dashboard

**Developed using:**
- Streamlit
- Python
- Pandas
- NumPy
- Plotly
- Seaborn
- Matplotlib

"""
)
# ==========================================
# PART 4 - Insights & Professional Footer
# ==========================================

st.write("---")
st.header("💡 Key Insights")

# -----------------------------
# Automatic Insights
# -----------------------------

top_artist = filtered["artists"].mode()[0] if not filtered.empty else "N/A"
top_genre = filtered["track_genre"].mode()[0] if not filtered.empty else "N/A"
avg_popularity = round(filtered["popularity"].mean(),2)

highest_energy = filtered.loc[filtered["energy"].idxmax(),"track_name"] if not filtered.empty else "N/A"
highest_dance = filtered.loc[filtered["danceability"].idxmax(),"track_name"] if not filtered.empty else "N/A"

col1,col2 = st.columns(2)

with col1:

    st.success(f"""
### 🎤 Most Frequent Artist

**{top_artist}**
""")

    st.info(f"""
### 🎼 Most Common Genre

**{top_genre}**
""")

    st.warning(f"""
### ⭐ Average Popularity

**{avg_popularity}**
""")

with col2:

    st.success(f"""
### ⚡ Highest Energy Song

**{highest_energy}**
""")

    st.info(f"""
### ❤️ Highest Danceability Song

**{highest_dance}**
""")

# --------------------------------
# Feature Comparison
# --------------------------------

st.write("---")
st.header("🎵 Audio Feature Comparison")

compare = st.multiselect(
    "Select Features",
    [
        "danceability",
        "energy",
        "speechiness",
        "acousticness",
        "instrumentalness",
        "liveness",
        "valence"
    ],
    default=["danceability","energy","valence"]
)

if len(compare)>0:

    fig = px.box(
        filtered,
        y=compare,
        template="plotly_dark",
        color_discrete_sequence=["#1DB954"]
    )

    st.plotly_chart(fig,use_container_width=True)

# --------------------------------
# Correlation Table
# --------------------------------

st.write("---")

st.header("📊 Correlation Matrix Table")

corr_table = filtered.select_dtypes(include=np.number).corr()

st.dataframe(
    corr_table,
    use_container_width=True
)

# --------------------------------
# Raw Dataset
# --------------------------------

st.write("---")

with st.expander("📂 View Complete Dataset"):

    st.dataframe(
        filtered,
        use_container_width=True,
        height=400
    )

# --------------------------------
# Download Button
# --------------------------------

csv = filtered.to_csv(index=False)

st.download_button(

    "📥 Download Current Dataset",

    csv,

    "Spotify_Filtered.csv",

    "text/csv"

)

# --------------------------------
# About Project
# --------------------------------

st.write("---")

st.header("📘 About Project")

st.markdown("""

### Spotify Songs Exploratory Data Analysis

This dashboard explores Spotify songs using
interactive visualizations and statistical analysis.

### Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Seaborn
- Matplotlib

### Dashboard Features

✅ Interactive Filters

✅ KPI Cards

✅ Histogram

✅ Scatter Plots

✅ Correlation Heatmap

✅ Radar Chart

✅ Boxplots

✅ Download CSV

✅ Search Songs

✅ Automatic Insights

""")

# --------------------------------
# Sidebar Information
# --------------------------------

st.sidebar.write("---")

st.sidebar.markdown("## 📈 Dashboard Statistics")

st.sidebar.metric("Rows",len(filtered))

st.sidebar.metric("Columns",len(filtered.columns))

st.sidebar.metric("Genres",filtered["track_genre"].nunique())

st.sidebar.metric("Artists",filtered["artists"].nunique())

st.sidebar.metric("Albums",filtered["album_name"].nunique())

# --------------------------------
# Footer
# --------------------------------

st.write("---")

st.markdown("""
<center>

# 🎵 Spotify Analytics Dashboard

### Exploratory Data Analysis Project

Developed using

**Python | Streamlit | Plotly | Pandas | NumPy | Seaborn**

---

Created by **Susmita Gurav**

B.Tech Artificial Intelligence & Data Science

DBATU University

2026

</center>
""",unsafe_allow_html=True)