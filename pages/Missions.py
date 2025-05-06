import streamlit as st

st.title("🛰️ Notable Space Missions")
st.markdown("Explore some of the most iconic missions in the history of space exploration.")

missions = [
    {
        "name": "Apollo 11",
        "year": "1969",
        "desc": "🚀 First crewed Moon landing by NASA. Neil Armstrong became the first human to step on the Moon.",
        "img": "https://tse3.mm.bing.net/th?id=OIP.UR0_SnnB3nDdJbjh7mupuwHaEK&pid=Api&P=0&h=180"
    },
    {
        "name": "Voyager 1",
        "year": "1977",
        "desc": "🌌 Farthest human-made object. It continues to send data from interstellar space.",
        "img": "https://cdn.mos.cms.futurecdn.net/2rzDuuKcnCjrLPrZnPE4qE-1200-80.jpg"
    },
    {
        "name": "Curiosity Rover",
        "year": "2012",
        "desc": "🔬 Mars rover exploring the Martian surface for signs of water and life.",
        "img": "https://tse4.mm.bing.net/th?id=OIP.eorp9EMbqj_Al0WhXZ3UfwHaEK&pid=Api&P=0&h=180"
    },
    {
        "name": "James Webb Telescope",
        "year": "2021",
        "desc": "🔭 Most powerful space telescope, capturing early galaxies and stellar nurseries.",
        "img": "https://d18x2uyjeekruj.cloudfront.net/wp-content/uploads/2022/08/nasa_jwst-1024x576.jpg"
    }
]

for mission in missions:
    st.subheader(f"🛰️ {mission['name']} ({mission['year']})")
    st.image(mission["img"], use_container_width=True)
    st.markdown(f"{mission['desc']}")
    st.markdown("---")

