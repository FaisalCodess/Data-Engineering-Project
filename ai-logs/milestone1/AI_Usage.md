# AI usage log, Milestone 1

**Tool:** Claude Code.
**Model:** Claude Sonnet 5.5.
**Claude Code version:** 2.1.325.

## 1. Data acquisition code

We mainly used AI to help write the data acquisition code in `src/extract.py`.

- **`fetch_all()`:** AI helped us write the function that requests the country data from the API and returns all of it.
- **`flatten()`:** AI helped us write the function that turns the nested JSON records into a flat table, which we saved as `data/raw/countries_flat.csv`.
- We ran the code, checked the output against the raw JSON in `data/raw/countries_raw.json`, and edited it where needed.

## 2. Cleaning and visualization code

AI also helped us write parts of `src/clean.py` and `src/visualization.py` so that the outputs came out cleaner.

- **`clean.py`:** help with the logic that fills missing values and produces `data/clean/countries_clean.csv`.
- **`visualization.py`:** help with the plotting code and formatting for the figures saved in `figures/`.
- We reviewed the generated code and the resulting outputs and adjusted them ourselves.

## 3. Unfamiliar libraries

We relied on AI to work with libraries we did not know well and that the project needed.

- Libraries involved: `requests`, `python-dotenv`, `pathlib`, `os` and `json`.
- We used it to understand how to use these libraries and to fix errors we hit when calling them.

## 4. Report

Finally, AI helped us draft and refine the report (`report/Milestone1_Report.pdf`).

- We used it to improve the wording and structure of text we wrote.
- We checked the final report against our own code and results.
