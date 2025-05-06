import streamlit as st
import pandas as pd

st.title("🪐 Planets of the Solar System")

planets = {
    "Planet": ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"],
    "Diameter (km)": [4879, 12104, 12742, 6779, 139820, 116460, 50724, 49244],
    "Moons": [0, 0, 1, 2, 79, 83, 27, 14],
    "Distance from Sun (million km)": [58, 108, 150, 228, 778, 1427, 2871, 4495]
}

df = pd.DataFrame(planets)
st.dataframe(df, use_container_width=True)
