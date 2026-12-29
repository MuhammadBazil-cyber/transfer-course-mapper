---
name: verify
description: "Check a change to the Transfer Course Mapper by running the tests and the app and trying to break it. Use before committing any change to mapper.py, app.py or the CSVs, but not for README edits alone."
user-invocable: true
---

Run everything from ~/projects/transfer-course-mapper.

1. Tests: .venv/bin/python -m pytest -v
2. Demo: .venv/bin/python demo.py. 40 credits should give MATH 231. 61 credits should give MATH 231, MATH 241, CS 173, CS 225.
3. App: start .venv/bin/streamlit run app.py --server.headless true, wait a few seconds, check that http://localhost:8501 loads, then stop it.
4. Try to break it: 0 credits, a course typed in lowercase, extra spaces or commas, a course that won't transfer, the same course both picked and typed.
5. Say what you ran and what it showed. If something failed, give the error.
