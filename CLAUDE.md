# Transfer Course Mapper

## Project
A Streamlit app that helps Harper College students see:
- which of their courses count toward a target school and major,
- which requirements are still missing,
- what to take next semester.
- First target: UIUC, Mathematics and Computer Science.

## Stack
- Python 3
- Streamlit (the web page)
- pandas (reading and working with the data)
- pytest (tests)
- Data lives in CSV files under `data/`.

## How to work with me
- I am a beginner and I am learning every step.
- Before any change, explain in plain words what you will do and why, then wait for my OK.
- Make one small change at a time.
- Never install a package without asking me first.
- Never commit secrets (API keys, passwords, `.env` files) or anything in `.venv/`.

## Code layout
- `mapper.py` holds all the logic (matching courses, finding gaps, suggesting next courses).
- Every function in `mapper.py` must have pytest tests.
- `app.py` only draws the page. It calls `mapper.py` and puts no logic of its own.

## Data rule
- Never invent a course equivalency. Only add what an official source says.
- Every row in a data CSV must have:
  - `source_url`: the page where the equivalency was found,
  - `checked_on`: the date it was checked (YYYY-MM-DD).
