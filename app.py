import streamlit as st

st.set_page_config(page_title="Simple YouTube Demo", layout="wide")

st.title("YouTube Demo")

# --- Search Bar ---
search_query = st.text_input("Search YouTube", placeholder="Search...")

st.write("---")

# --- Fake Video Grid ---
st.header("Recommended Videos")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://placehold.co/320x180", caption="Demo Video 1")
    st.text("Amazing Demo Video 1")
    st.caption("10M views • 1 year ago")

with col2:
    st.image("https://placehold.co/320x180", caption="Demo Video 2")
    st.text("Amazing Demo Video 2")
    st.caption("5M views • 6 months ago")

with col3:
    st.image("https://placehold.co/320x180", caption="Demo Video 3")
    st.text("Amazing Demo Video 3")
    st.caption("2M views • 2 weeks ago")

st.write("---")
st.write("This is only a UI demo — no real YouTube data is used.")
