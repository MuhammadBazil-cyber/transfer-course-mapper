import streamlit as st
from mapper import load_equivalencies, load_requirements, plan_next_semester

st.title("Transfer Course Mapper")
credits = st.number_input("Credits earned", min_value=0, step=1, value=0)
df = load_equivalencies("data/equivalencies.csv")
picked = st.multiselect("Courses you've taken", df["harper_course"])
typed = st.text_input("Other courses, separated by commas")
taken = picked + [c.strip() for c in typed.split(",") if c.strip()]

requirements = load_requirements("data/uiuc_requirements.csv")
missing, not_counted = plan_next_semester(df, taken, "UIUC", requirements, credits)

st.subheader("Take next")
for course in missing:
    st.write(course)

st.subheader("Won't transfer")
for course in not_counted:
    st.write(course)
