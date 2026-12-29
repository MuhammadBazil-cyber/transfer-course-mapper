import pytest

from mapper import (
    REQUIRED_COLUMNS,
    load_equivalencies,
    load_requirements,
    match_courses,
    missing_requirements,
    normalize_code,
    plan_next_semester,
)

# Practice data only: these codes and links are fake on purpose.
GOOD_CSV = (
    "harper_course,harper_title,target_school,target_course,credits,source_url,checked_on\n"
    "TEST 101,Practice Course A,TEST U,PRAC 100,,https://example.com/a,2026-01-01\n"
    "TEST 102,Practice Course B,TEST U,PRAC 200,3,https://example.com/b,2026-01-01\n"
)

def test_good_file_loads(tmp_path):
    # Write the practice CSV into a temporary folder pytest gives us.
    csv_file = tmp_path / "equivalencies.csv"
    csv_file.write_text(GOOD_CSV)

    table = load_equivalencies(csv_file)

    assert len(table) == 2
    assert list(table.columns) == REQUIRED_COLUMNS

BAD_CSV = (
    "harper_course,harper_title,target_school,target_course,credits,checked_on\n"
    "TEST 101,Practice Course A,TEST U,PRAC 100,,2026-01-01\n"
)

def test_missing_column_is_caught(tmp_path):
    csv_file = tmp_path / "Bad_equivalencies.csv"
    csv_file.write_text(BAD_CSV)
    with pytest.raises(ValueError, match="source_url"):
        load_equivalencies(csv_file)

def test_match_courses_splits_counted_and_not():
    df = load_equivalencies("data/equivalencies.csv")
    taken = ["MTH 200", "CSC 121", "ART 101"]
    counted, not_counted = match_courses(df, taken, "UIUC")
    assert set(counted["harper_course"]) == {"MTH 200", "CSC 121"}
    assert not_counted == ["ART 101"]

def test_missing_under_50_credits():
    reqs = load_requirements("data/uiuc_requirements.csv")
    assert missing_requirements({"CS 124", "MATH 220"}, reqs, 40) == ["MATH 231"]

def test_missing_50_plus_credits():
    reqs = load_requirements("data/uiuc_requirements.csv")
    assert missing_requirements({"CS 124", "MATH 220"}, reqs, 
    61) == ["MATH 231", "MATH 241", "CS 173", "CS 225"]

# MTH 200 counts as MATH 220 and CSC 121 as CS 124. ART 101 has no UIUC match.
TAKEN = ["MTH 200", "CSC 121", "ART 101"]

def test_plan_next_semester_under_50_credits():
    df = load_equivalencies("data/equivalencies.csv")
    reqs = load_requirements("data/uiuc_requirements.csv")
    missing, not_counted = plan_next_semester(df, TAKEN, "UIUC", reqs, 40)
    assert missing == ["MATH 231"]
    assert not_counted == ["ART 101"]

def test_plan_next_semester_50_plus_credits():
    df = load_equivalencies("data/equivalencies.csv")
    reqs = load_requirements("data/uiuc_requirements.csv")
    missing, not_counted = plan_next_semester(df, TAKEN, "UIUC", reqs, 61)
    assert missing == ["MATH 231", "MATH 241", "CS 173", "CS 225"]
    assert not_counted == ["ART 101"]

def test_normalize_code():
    assert normalize_code("mth 200") == "MTH 200"
    assert normalize_code("MTH200") == "MTH 200"
    assert normalize_code("  csc  121 ") == "CSC 121"