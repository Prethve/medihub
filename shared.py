import pandas as pd
from datetime import datetime, date
from pydantic import BaseModel, field_validator


def load_medicines():
    """Return the medicine inventory as a list of Medicine objects."""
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

    medicines = []
    for row in df.itertuples():
        try:
            medicines.append(Medicine(
                name=row.medicine,
                count=row.count,
                unit=row.unit,
                expiry=row.expiry_date,
                min=row.min_threshold,
            ))
        except ValueError as e:
            print('--------------------------------')
            print(f"Failed: {type(e).__name__}: {e}")
            print('--------------------------------')
    return medicines


class Medicine(BaseModel):
    name: str
    count: int
    unit: str
    expiry: datetime
    min: int

    @field_validator("count", "min")
    @classmethod
    def non_negative(cls, value):
        if value < 0:
            raise ValueError("Value must be greater than 0!")
        return value

    @field_validator("expiry")
    @classmethod
    def not_expired(cls, value):
        if value.date() < date.today():
            raise ValueError("Medicine has expired!")
        return value
