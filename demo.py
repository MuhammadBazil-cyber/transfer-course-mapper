from mapper import load_equivalencies, match_courses

df = load_equivalencies("data/equivalencies.csv")
taken = ["MTH 200", "CSC 121", "ART 101"]
counted, not_counted = match_courses(df, taken, "UIUC")

print("Transfers to UIUC:", counted["harper_course"].tolist())
print("Doesn't transfer:", not_counted )