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


# HR Statistical Analysis & Trend Identification (Week 2)

Descriptive and inferential statistics on the cleaned HR dataset from Week 1 (`hr_cleaned.csv`, 1,000 employees).

## Files
| File | Purpose |
|---|---|
| `hr_statistical_analysis.ipynb` | Full analysis with comments and outputs (executed) |
| `hr_cleaned.csv` | Input data (output of the Week 1 cleaning project) |
| `HR_statistical_outputs.xlsx` | Raw statistical outputs: descriptive stats, frequencies, correlations, test results, regression, trends |
| `analysis_results.json` | Same results, machine-readable |
| `figures/` | All charts used in the report |
| `HR_Statistical_Analysis_Report.docx` | Written report with interpretation and recommendations |

## What was done
1. Descriptive statistics (central tendency, variability, shape) and department summary
2. Normality tests and IQR outlier detection
3. Visuals: histograms, box plots, correlation heatmaps, scatter plots, trend charts
4. 14 hypothesis tests (Welch t-test, ANOVA + Tukey, Kruskal-Wallis, Mann-Whitney, Spearman, chi-square) with effect sizes
5. Multiple linear regression for salary (R-squared about 0.90)
6. Trends by hire year, tenure band and department

## Run
```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels openpyxl jupyter
jupyter nbconvert --to notebook --execute --inplace hr_statistical_analysis.ipynb
```
