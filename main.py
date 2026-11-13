import streamlit as st
import pandas as pd
from datetime import datetime, date
from pydantic import BaseModel, field_validator

# Temporary layout debugging outlines
st.markdown("""
<style>
    /* Outlines all st.container and st.columns blocks */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 2px dashed #ff4b4b !important;
        padding: 4px;
    }
    /* Outlines individual columns */
    div[data-testid="stColumn"] {
        border: 1px dotted #0068c9 !important;
    }
    /* Outlines individual widgets and text elements */
    div[data-testid="stElementContainer"] {
        outline: 1px solid rgba(0, 200, 83, 0.4) !important;
    }
</style>
""", unsafe_allow_html=True)


df = pd.DataFrame({
    "medicine": [
        "Paracetamol 500mg",
        "Ibuprofen 200mg",
        "Cetirizine 10mg",
        "Loperamide 2mg",
        "Oral rehydration salts",
        "Antacid tablets",
        "Cough syrup",
        "Throat lozenges",
        "Nasal decongestant spray",
        "Antiseptic wipes",
    ],
    "count": [24, 12, 9, 6, 15, 18, 2, 30, 1, 20],
    "unit": [
        "tablets", "tablets", "tablets", "capsules", "sachets",
        "tablets", "bottles", "lozenges", "bottles", "wipes",
    ],
    "expiry_date": pd.to_datetime([
        "2027-08-15", "2027-03-31", "2026-12-20", "2027-05-10", "2027-01-25",
        "2028-02-14", "2026-11-18", "2027-09-30", "2026-10-15", "2027-11-05",
    ]),
    "min_threshold": [10, 20, 12, 10, 8, 10, 1, 10, 2, 10],
})

class Medicine(BaseModel):
    name: str
    count: int
    unit: str
    expiry: datetime
    min: int

    @field_validator('count', 'min')
    @classmethod
    def non_negative(cls, value):
        if value < 0:
            raise ValueError('Value must be greater than 0!')
        return value

    ## Field validator for expired dates, but need to handle the case where proper UI is shown when dates are expired
    # @field_validator('expiry')
    # @classmethod
    # def not_expired(cls, value):
    #     if value.date() < date.today():
    #         raise ValueError('Medicine has been expired!')
    #     return value

def status(med: Medicine):
    """Render a row with medicine name, expiry, quantity bar, and stock status."""
    max_qty = 30
    percent = med.count / max_qty * 100

    # Determine colour and label from quantity percentage
    if percent > 30:
        color_name, label = "green", "In stock"
    elif percent > 10:
        color_name, label = "orange", "Low stock"
    else:
        color_name, label = "red", "Critical"

    with st.container(border=True):
        name_col, bar_col, qty_col = st.columns(
            [2, 4, 1], vertical_alignment="center"
        )

        # Medicine name + expiry info
        name_col.markdown(f"**{med.name}**")
        name_col.caption(
            f"Expires {med.expiry.strftime('%Y-%m-%d')} "
            f"({(med.expiry.date() - date.today()).days} days)"
        )

        # Native progress bar coloured by stock level
        bar_col.progress(med.count / max_qty, text=f"{label} {med.unit}")
        bar_col.markdown(f":{color_name}[{label} ({med.unit})]")

        # Quantity number + status badge
        qty_col.metric("", med.count, )


# Render one row per medicine
for med in df.itertuples():
    status(Medicine(
    name=med.medicine,
    count=med.count,
    unit=med.unit,
    expiry=med.expiry_date,
    min=med.min_threshold,
))
