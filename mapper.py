"""Logic for Transfer Course Mapper.

All the thinking lives here. app.py only draws the page.
"""

import pandas as pd

# The seven columns every equivalencies CSV must have.
REQUIRED_COLUMNS = [
    "harper_course",
    "harper_title",
    "target_school",
    "target_course",
    "credits",
    "source_url",
    "checked_on",
]


def load_equivalencies(path):
    """Read an equivalencies CSV and return it as a pandas DataFrame.

    Stops with a ValueError if any required column is missing.
    """
    table = pd.read_csv(path)

    # Collect every required column that is not in the file's header.
    missing = [column for column in REQUIRED_COLUMNS if column not in table.columns]
    if missing:
        raise ValueError(f"missing column(s): {', '.join(missing)}")

    return table
