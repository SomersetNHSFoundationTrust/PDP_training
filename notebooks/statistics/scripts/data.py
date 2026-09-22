import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

px.defaults.template = "plotly_white"

# Reproducibility
rng = np.random.default_rng(42)

n = 5000

# --------------------------------------------------
# Generate admission dates with annual seasonality
# --------------------------------------------------

date_range = pd.date_range(
    start="2024-01-01",
    end="2025-12-31",
    freq="D"
)

# Day of year runs from 1 to 365 or 366
day_of_year = date_range.dayofyear.to_numpy()

# Admissions are more likely during winter and less likely during summer
seasonal_weight = (
    1
    + 0.35 * np.cos(
        2 * np.pi * (day_of_year - 15) / 365.25
    )
)

# Slightly lower activity at weekends
weekday_weight = np.where(
    date_range.dayofweek < 5,
    1.0,
    0.85
)

date_probabilities = seasonal_weight * weekday_weight
date_probabilities = date_probabilities / date_probabilities.sum()

admission_dates = rng.choice(
    date_range,
    size=n,
    replace=True,
    p=date_probabilities
)

ages = (
    rng.triangular(
        left=18,
        mode=75,
        right=95,
        size=n
    )
    .round()
    .astype(int)
)

# --------------------------------------------------
# Core demographics
# --------------------------------------------------

df = pd.DataFrame({
    "Patient_ID": range(1, n + 1),
    "Admission_Date": pd.to_datetime(admission_dates),
    "Age": ages,
    "Sex": rng.choice(
        ["Male", "Female"],
        n,
        p=[0.48, 0.52]
    ),
    "Systolic_BP": (
        rng.normal(
            loc=125,
            scale=15,
            size=n
        )
        .round()
        .astype(int)
    )
    })


# --------------------------------------------------
# Admission method
# --------------------------------------------------

df["Admission_Method"] = rng.choice(
    ["Emergency", "Elective", "Day Case"],
    n,
    p=[0.45, 0.35, 0.20]
)

departments = [
    "Cardiology",
    "ENT",
    "General Surgery",
    "Orthopedics",
    "Ophthalmology",
    "Gastroenterology",
    "Elderly Services",
    "Urology",
    "Gynecology",
    "Neurology",
    "Oncology",
    "Renal Unit",
    "Physiotherapy",
    "Sexual Health",
    "Breast Screening",
    "Hematology",
    "Anaesthetics",
    "Neonatal Unit",
    "Nutrition and Dietetics",
    "Obstetrics and Gynecology"
]

weights = [
    0.12,
    0.10,
    0.10,
    0.10,
    0.08,
    0.08,
    0.08,
    0.06,
    0.05,
    0.05,
    0.05,
    0.02,
    0.03,
    0.02,
    0.02,
    0.01,
    0.005,
    0.005,
    0.005,
    0.015
]

df["Department"] = rng.choice(
    departments,
    n,
    p=weights
)


# --------------------------------------------------
# Generate admission times
# --------------------------------------------------

emergency_hour_probabilities = np.array([
    0.020, 0.015, 0.012, 0.010,
    0.012, 0.018, 0.025, 0.035,
    0.045, 0.055, 0.060, 0.065,
    0.070, 0.070, 0.070, 0.070,
    0.065, 0.060, 0.055, 0.050,
    0.045, 0.038, 0.030, 0.025
])

planned_hour_probabilities = np.array([
    0.000, 0.000, 0.000, 0.000,
    0.000, 0.005, 0.025, 0.100,
    0.180, 0.190, 0.160, 0.120,
    0.080, 0.055, 0.035, 0.020,
    0.012, 0.008, 0.005, 0.003,
    0.002, 0.000, 0.000, 0.000
])

# Ensure probabilities sum to 1
emergency_hour_probabilities /= emergency_hour_probabilities.sum()
planned_hour_probabilities /= planned_hour_probabilities.sum()

emergency_mask = df["Admission_Method"] == "Emergency"

hours = np.empty(n, dtype=int)

hours[emergency_mask] = rng.choice(
    np.arange(24),
    size=emergency_mask.sum(),
    p=emergency_hour_probabilities
)

hours[~emergency_mask] = rng.choice(
    np.arange(24),
    size=(~emergency_mask).sum(),
    p=planned_hour_probabilities
)

minutes = rng.integers(0, 60, n)

df["Admission_Time"] = (
    pd.to_datetime(hours, unit="h")
    + pd.to_timedelta(minutes, unit="m")
).strftime("%H:%M")


# --------------------------------------------------
# Comorbidities increase with age
# --------------------------------------------------

mean_comorbidity = np.clip(
    (df["Age"] - 30) / 20,
    0.5,
    5
)

df["Comorbidity_Count"] = rng.poisson(
    mean_comorbidity
)

df["Previous_Admissions"] = rng.poisson(
    1.5 + 0.03 * (df["Age"] - 18)
).clip(0, 20).astype(int)


# --------------------------------------------------
# Length of stay
# --------------------------------------------------

df["Length_of_Stay_Days"] = 0.0

day_case_mask = df["Admission_Method"] == "Day Case"
elective_mask = df["Admission_Method"] == "Elective"
emergency_mask = df["Admission_Method"] == "Emergency"

# Day Case stays are always less than one day
df.loc[day_case_mask, "Length_of_Stay_Days"] = rng.uniform(
    0.1,
    0.9,
    day_case_mask.sum()
)

# Elective admissions
df.loc[elective_mask, "Length_of_Stay_Days"] = (
    2
    + df.loc[elective_mask, "Comorbidity_Count"] * 0.7
    + rng.lognormal(
        mean=0.2,
        sigma=0.6,
        size=elective_mask.sum()
    )
)

# Emergency admissions
df.loc[emergency_mask, "Length_of_Stay_Days"] = (
    3
    + df.loc[emergency_mask, "Comorbidity_Count"] * 0.9
    + rng.lognormal(
        mean=0.6,
        sigma=0.8,
        size=emergency_mask.sum()
    )
)

df["Length_of_Stay_Days"] = (
    df["Length_of_Stay_Days"]
    .clip(lower=0.1)
    .round(1)
)


# --------------------------------------------------
# Cost related to length of stay and complexity
# --------------------------------------------------

df["Cost"] = (
    500
    + df["Length_of_Stay_Days"] * 850
    + df["Comorbidity_Count"] * 400
    + rng.normal(0, 500, n)
)

df["Cost"] = (
    df["Cost"]
    .clip(lower=250)
    .round(2)
)


# --------------------------------------------------
# Readmission probability
# --------------------------------------------------

logit = (
    -3
    + 0.025 * df["Age"]
    + 0.30 * df["Comorbidity_Count"]
    + 0.06 * df["Length_of_Stay_Days"]
)

readmission_probability = 1 / (1 + np.exp(-logit))

df["Readmitted_30_Days"] = (
    rng.random(n) < readmission_probability
).astype(int)


# --------------------------------------------------
# Sort chronologically and arrange columns
# --------------------------------------------------

df = (
    df.sort_values("Admission_Date")
    .reset_index(drop=True)
)

df = df[
    [
        "Patient_ID",
        "Admission_Date",
        "Admission_Time",
        "Age",
        "Sex",
        "Systolic_BP",
        "Admission_Method",
        "Department",
        "Length_of_Stay_Days",
        "Comorbidity_Count",
        "Cost",
        "Previous_Admissions",
        "Readmitted_30_Days"
    ]
]

df.to_csv(
    "../data/nhs_admissions.csv",
    index=False
)