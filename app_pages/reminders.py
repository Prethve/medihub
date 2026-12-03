import streamlit as st
from datetime import date
from shared import load_medicines


# --- Upcoming expirations ---
st.subheader("Upcoming expirations", icon=":material/calendar_today:")

meds = load_medicines()
today = date.today()

# Sort by days until expiry
sorted_meds = sorted(meds, key=lambda m: (m.expiry.date() - today).days)

expiring_soon = [m for m in sorted_meds if 0 <= (m.expiry.date() - today).days <= 30]
expiring_later = [m for m in sorted_meds if 30 < (m.expiry.date() - today).days <= 90]
expired = [m for m in sorted_meds if (m.expiry.date() - today).days < 0]

if expired:
    st.warning(":red-badge[Expired] These medicines have passed their expiry date:")
    for med in expired:
        days = abs((med.expiry.date() - today).days)
        st.markdown(f"- **{med.name}** — expired {days} days ago")

if expiring_soon:
    st.warning(":orange-badge[Expiring soon] These will expire within 30 days:")
    for med in expiring_soon:
        days = (med.expiry.date() - today).days
        st.markdown(f"- **{med.name}** — expires in {days} days")

if expiring_later:
    st.info(":blue-badge[Expiring later] These will expire within 90 days:")
    for med in expiring_later:
        days = (med.expiry.date() - today).days
        st.markdown(f"- **{med.name}** — expires in {days} days")

if not expired and not expiring_soon and not expiring_later:
    st.success("No medicines are nearing expiration.")

st.divider()

# --- Today's schedule ---
st.subheader("Today's schedule", icon=":material/sunny:")

st.markdown("""
Take medicines as prescribed by your doctor. Set up your prescriptions below to get personalized daily reminders.
""")

# Placeholder for prescription-based schedule
with st.container(border=True):
    st.markdown("No active schedule yet")
    st.caption("Upload your prescriptions to get a daily dose schedule.")

st.divider()

# --- Agent tools (future) ---
st.subheader("Agent tools", icon=":material/robot:")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("**:material/photo_camera: Receipt Scanner**")
        st.caption("Scan pharmacy receipts to auto-update your inventory")
        st.button("Upload receipt", type="primary", disabled=True)

with col2:
    with st.container(border=True):
        st.markdown("**:material/assignment: Prescription Scanner**")
        st.caption("Upload prescriptions for dose reminders and refill alerts")
        st.button("Upload prescription", disabled=True)
