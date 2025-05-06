import streamlit as st

st.set_page_config(page_title="Explore Space", layout="centered")

st.title("🚀 Welcome to Explore Space")
st.markdown(
    """
    <div style='text-align: center;'>
        <h2>Discover the mysteries of the universe</h2>
        <p style='font-size:18px;'>Navigate through the cosmos, explore planets, iconic missions, and see breathtaking images of space.</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.image(
    "http://pluspng.com/img-png/nasa-logo-png-nasa-logo-1664.png",
    caption="NASA – Exploring the Unknown",
    use_container_width=True
)

st.markdown("---")
st.markdown("🌌 Use the **sidebar** to start your journey through space.")

