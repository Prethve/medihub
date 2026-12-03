import streamlit as st
from datetime import date
from shared import load_medicines, Medicine


def status_row(med: Medicine):
    """Render a single medicine row with name, expiry, stock bar, and quantity."""
    max_qty = 30
    percent = med.count / max_qty

    if percent > .3:
        color_name, label = "green", "In stock"
    elif percent > .1:
        color_name, label = "orange", "Low stock"
    else:
        color_name, label = "red", "Critical"

    with st.container(border=True):
        name_col, bar_col, qty_col = st.columns([2, 4, 1], vertical_alignment="center")

        name_col.markdown(f"**{med.name}**")
        name_col.caption(
            f"Expires {med.expiry.strftime('%Y-%m-%d')} "
            f"({(med.expiry.date() - date.today()).days} days)"
        )

        bar_col.progress(percent)
        bar_col.markdown(f":{color_name}[{label} ({med.unit})]")

        qty_col.metric("Qty", med.count, label_visibility="collapsed")


for med in load_medicines():
    status_row(med)
