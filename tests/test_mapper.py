from mapper import REQUIRED_COLUMNS, load_equivalencies, match_courses
import pytest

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