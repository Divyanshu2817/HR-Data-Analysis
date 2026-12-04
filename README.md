# HR Data Collection & Cleaning

Cleaning pipeline for a simulated HR dataset (1,060 raw rows, 15 columns) using Python and pandas.

## Files
| File | Purpose |
|---|---|
| `generate_raw_data.py` | Creates the messy simulated dataset (`hr_raw.csv`, seed 42) |
| `hr_raw.csv` | Raw data with duplicates, missing values, mixed formats and invalid values |
| `hr_data_cleaning.ipynb` | Commented cleaning and validation notebook (executed, outputs included) |
| `hr_cleaned.csv` | Final cleaned dataset (1,000 rows, 16 columns) |
| `cleaning_log.json` | Before/after counts for every cleaning step |
| `cleaning_summary.png` | Chart: missing values before, salary by department after |
| `HR_Data_Cleaning_Report.docx` | Methodology report |

## Run
```bash
pip install pandas numpy matplotlib jupyter
python generate_raw_data.py
jupyter nbconvert --to notebook --execute --inplace hr_data_cleaning.ipynb
```

## Cleaning steps
1. Load as text and inspect missing values
2. Remove 60 duplicate rows
3. Standardise text (spaces, case, spelling variants)
4. Fix data types (salary text to numeric, 3 date formats to datetime)
5. Set impossible values (age 150, negative salary, rating 9...) to missing
6. Impute missing values (group medians / "Unknown" labels)
7. Validate with 9 assertion checks
8. Export `hr_cleaned.csv`
