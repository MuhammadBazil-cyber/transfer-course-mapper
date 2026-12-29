from mapper import (
    load_equivalencies,
    load_requirements,
    match_courses,
    plan_next_semester,
)

df = load_equivalencies("data/equivalencies.csv")
taken = ["MTH 200", "CSC 121", "ART 101"]
counted, not_counted = match_courses(df, taken, "UIUC")

print("Transfers to UIUC:", counted["harper_course"].tolist())
print("Doesn't transfer:", not_counted )
requirements = load_requirements("data/uiuc_requirements.csv")

missing, not_counted = plan_next_semester(df, taken, "UIUC", requirements, 61)

print("Still needed:", missing)
