"""
generate_raw_data.py
Creates a SIMULATED, deliberately messy HR dataset (hr_raw.csv).
A fixed random seed is used so the output is reproducible.

Messiness injected (to be fixed later in the cleaning step):
  * duplicate employee records
  * missing values in several columns
  * inconsistent text formatting (case, spaces, spelling variants)
  * dates in mixed formats
  * numbers stored as text (currency symbols, commas, "N/A")
  * impossible / outlier values (negative salary, age 150, rating 9)
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 1000

first = ["Aarav", "Vivaan", "Aditya", "Ananya", "Diya", "Ishaan", "Kavya", "Rohan", "Saanvi", "Arjun",
         "Meera", "Karan", "Priya", "Neha", "Rahul", "Sneha", "Amit", "Pooja", "Vikram", "Simran",
         "Harpreet", "Gurpreet", "Manpreet", "Jaspreet", "Nikhil", "Tanvi", "Sahil", "Riya", "Yash", "Isha"]
last = ["Sharma", "Verma", "Singh", "Kumar", "Gupta", "Mehta", "Patel", "Reddy", "Nair", "Jain",
        "Kaur", "Chopra", "Malhotra", "Bansal", "Agarwal", "Mishra", "Yadav", "Joshi", "Iyer", "Das"]

dept_sal = {"HR": 450000, "Engineering": 900000, "Sales": 600000, "Finance": 700000,
            "Marketing": 550000, "Operations": 500000, "IT Support": 480000}
depts = list(dept_sal)
cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Pune", "Chandigarh", "Jalandhar"]
edu = ["High School", "Bachelor's", "Master's", "PhD"]
gender = ["Male", "Female"]
status = ["Active", "Resigned", "Terminated"]

df = pd.DataFrame({
    "employee_id": [f"EMP{1000 + i}" for i in range(N)],
    "full_name": [f"{rng.choice(first)} {rng.choice(last)}" for _ in range(N)],
    "gender": rng.choice(gender, N),
    "age": rng.integers(22, 60, N),
    "department": rng.choice(depts, N, p=[.08, .25, .18, .12, .12, .15, .10]),
    "job_title": rng.choice(["Associate", "Analyst", "Senior Analyst", "Manager", "Lead"], N,
                            p=[.30, .30, .20, .12, .08]),
    "city": rng.choice(cities, N),
    "education": rng.choice(edu, N, p=[.10, .50, .35, .05]),
    "hire_date": pd.to_datetime("2015-01-01") + pd.to_timedelta(rng.integers(0, 3600, N), unit="D"),
    "years_experience": rng.integers(0, 30, N),
    "annual_salary": 0,
    "performance_rating": rng.choice([1, 2, 3, 4, 5], N, p=[.05, .15, .40, .28, .12]),
    "training_hours": rng.integers(0, 80, N),
    "absent_days": rng.integers(0, 25, N),
    "employment_status": rng.choice(status, N, p=[.80, .15, .05]),
})
df["years_experience"] = np.minimum(df["years_experience"], df["age"] - 21)
base = df["department"].map(dept_sal)
df["annual_salary"] = (base * (1 + df["years_experience"] * 0.03) * rng.normal(1, .08, N)).round(-2).astype(int)

# ---------- inject mess ----------
raw = df.copy()
raw["hire_date"] = raw["hire_date"].dt.strftime("%Y-%m-%d")

# 1. mixed date formats
idx = rng.choice(N, 250, replace=False)
raw.loc[idx[:120], "hire_date"] = pd.to_datetime(raw.loc[idx[:120], "hire_date"]).dt.strftime("%d/%m/%Y")
raw.loc[idx[120:], "hire_date"] = pd.to_datetime(raw.loc[idx[120:], "hire_date"]).dt.strftime("%d %b %Y")

# 2. inconsistent text
raw["department"] = raw["department"].astype(object)
i = rng.choice(N, 150, replace=False)
raw.loc[i[:50], "department"] = raw.loc[i[:50], "department"].str.upper()
raw.loc[i[50:100], "department"] = raw.loc[i[50:100], "department"].str.lower() + " "
raw.loc[i[100:], "department"] = "  " + raw.loc[i[100:], "department"]
raw.loc[raw["department"].str.strip().str.lower() == "it support", "department"] = \
    raw.loc[raw["department"].str.strip().str.lower() == "it support", "department"].apply(
        lambda s: rng.choice([s, "IT-Support", "I.T. Support"]))
i = rng.choice(N, 120, replace=False)
raw.loc[i[:60], "gender"] = raw.loc[i[:60], "gender"].map({"Male": "M", "Female": "F"})
raw.loc[i[60:], "gender"] = raw.loc[i[60:], "gender"].str.lower()
i = rng.choice(N, 100, replace=False)
raw.loc[i, "full_name"] = raw.loc[i, "full_name"].str.upper()
i = rng.choice(N, 80, replace=False)
raw.loc[i, "full_name"] = "  " + raw.loc[i, "full_name"] + "  "
raw.loc[rng.choice(N, 60, replace=False), "city"] = "Bengaluru"
raw.loc[rng.choice(N, 40, replace=False), "city"] = "new delhi"
raw["employment_status"] = raw["employment_status"].astype(object)
raw.loc[rng.choice(N, 70, replace=False), "employment_status"] = "active"

# 3. salary as text
raw["annual_salary"] = raw["annual_salary"].astype(object)
i = rng.choice(N, 200, replace=False)
raw.loc[i[:100], "annual_salary"] = raw.loc[i[:100], "annual_salary"].apply(lambda v: f"₹{int(v):,}")
raw.loc[i[100:], "annual_salary"] = raw.loc[i[100:], "annual_salary"].apply(lambda v: f"{int(v):,}")
raw.loc[rng.choice(N, 15, replace=False), "annual_salary"] = "N/A"

# 4. impossible values
raw["age"] = raw["age"].astype(object)
raw.loc[rng.choice(N, 6, replace=False), "age"] = 150
raw.loc[rng.choice(N, 5, replace=False), "age"] = -1
raw.loc[rng.choice(N, 8, replace=False), "annual_salary"] = -50000
raw.loc[rng.choice(N, 5, replace=False), "annual_salary"] = 99000000
raw.loc[rng.choice(N, 10, replace=False), "performance_rating"] = 9
raw.loc[rng.choice(N, 6, replace=False), "training_hours"] = -10

# 5. missing values
raw["performance_rating"] = raw["performance_rating"].astype(object)
for col, n in [("age", 40), ("education", 70), ("city", 30), ("performance_rating", 90),
               ("training_hours", 60), ("years_experience", 45), ("gender", 25),
               ("hire_date", 20), ("absent_days", 35)]:
    raw.loc[rng.choice(N, n, replace=False), col] = np.nan
raw.loc[rng.choice(N, 15, replace=False), "full_name"] = np.nan
raw.loc[rng.choice(N, 10, replace=False), "department"] = ""

# 6. duplicates
dups = raw.sample(60, random_state=1)
raw = pd.concat([raw, dups], ignore_index=True).sample(frac=1, random_state=7).reset_index(drop=True)

raw.to_csv("hr_raw.csv", index=False)
print("hr_raw.csv written:", raw.shape)
