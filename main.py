import streamlit as st

st.set_page_config(page_title="MediHub", page_icon=":material/medication:", layout="wide")

page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Home", icon=":material/home:"),
        st.Page("app_pages/reminders.py", title="Reminders", icon=":material/notifications:"),
        st.Page("app_pages/inventory.py", title="Inventory", icon=":material/inventory_2:"),
    ],
    position="top",
)

st.title("MediHub", icon=":material/medication:")
page.run()
