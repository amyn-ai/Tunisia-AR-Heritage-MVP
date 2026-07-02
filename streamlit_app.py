import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

# Page Configuration
st.set_page_config(page_title="Amyn Othmen's Dashboard", layout="wide")

# Sidebar for Color Scheme Selection
st.sidebar.header("Select Color Scheme")
color_scheme = st.sidebar.selectbox(
    "Choose a color palette:",
    ["plasma", "viridis", "magma", "inferno", "cividis"]
)

# Header Section with Name and Flag
col1, col2 = st.columns([3, 1])
with col1:
    st.title("The Developer Amyn Othmen")
    st.subheader("Interactive Spiral Data Visualization")
with col2:
    # Using an emoji for the flag since it's built-in, 
    # or you can use st.image("url_to_flag_image")
    st.markdown("## 🇹🇳 Tunisia")
    

st.markdown("---")

# Sliders for interactivity
num_points = st.slider("Number of points in spiral", 1, 10000, 1100)
num_turns = st.slider("Number of turns in spiral", 1, 300, 31)

# Calculations
indices = np.linspace(0, 1, num_points)
theta = 2 * np.pi * num_turns * indices
radius = indices

x = radius * np.cos(theta)
y = radius * np.sin(theta)

df = pd.DataFrame({
    "x": x,
    "y": y,
    "idx": indices,
    "rand": np.random.randn(num_points),
})

# Visualization
st.altair_chart(alt.Chart(df, height=600, width=800)
    .mark_point(filled=True, shape='triangle')
    .encode(
        x=alt.X("x", axis=None),
        y=alt.Y("y", axis=None),
        color=alt.Color("idx", legend=None, scale=alt.Scale(scheme=color_scheme)),
        size=alt.Size("rand", legend=None, scale=alt.Scale(range=[1, 150])),
    ))