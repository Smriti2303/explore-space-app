import streamlit as st

st.title("🌌 Space Gallery")

images = [
    "https://png.pngtree.com/background/20230528/original/pngtree-planets-of-the-solar-system-in-black-background-with-several-planets-picture-image_2780322.jpg",
    "https://img.freepik.com/premium-photo/illustration-twelve-planets-our-solar-system-realistic-space-planet-isolated-icon-set_872147-7660.jpg",
    "https://img.freepik.com/premium-photo/realistic-solar-system-with-all-planets-sun-space_501072-80.jpg"
]

for img in images:
    st.image(img, use_container_width=True)
