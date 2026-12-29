"""Logic for Transfer Course Mapper.

All the thinking lives here. app.py only draws the page.
"""
import re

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

REQUIREMENT_COLUMNS = ["target_school", "requirement", "target_course", "when_needed"]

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

def load_requirements(path):
    table = pd.read_csv(path)
    # Collect every required column that is not in the file's header.
    missing = [column for column in REQUIREMENT_COLUMNS if column not in table.columns]
    if missing:
        raise ValueError(f"missing column(s): {', '.join(missing)}")
    
    return table

def normalize_code(code):
    code = code.strip().upper()
    match = re.match(r"^([A-Z]+)\s*(\d+[A-Z]?)$", code)
    if match:
        return f"{match.group(1)} {match.group(2)}"
    return code

def match_courses(df, taken, target_school):
    """Split the courses a student took into ones that count 
    at target_school and ones that don't.
    Returns two things: a DataFrame of the 
    matching rows, and a list of the
    courses in taken that have no match, 
    in the order they were given.
    """
    taken = list(dict.fromkeys(normalize_code(c) for c in taken))
    
    at_school = df[df["target_school"] == target_school]
    counted = at_school[at_school["harper_course"].isin(taken)]
    matched = set(counted["harper_course"])
    not_counted = [course for course in taken if course not in matched]
    return counted, not_counted

def missing_requirements(earned, requirements, credits):
    if credits < 50:
        requirements = requirements[requirements["when_needed"] == "all"]
    return [course for course in requirements["target_course"] if course not in earned]

def plan_next_semester(df, taken, target_school, requirements, credits):
    counted, not_counted = match_courses(df, taken, target_school)
    earned = set(counted["target_course"])
    missing = missing_requirements(earned, requirements, credits)
    return missing, not_counted
