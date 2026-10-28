# PDP Statistics Training

This repository contains statistics training materials developed for NHS analysts and other staff who use data in their roles.

The course is organised into four notebooks aligned with PDP Bands 4 to 7. Each statistical skill is presented as a self-contained chapter containing learning objectives, prerequisites, an explanation of the concept, a worked example, exercises, reflection prompts, a summary and further reading.

The emphasis is on understanding what each statistical method tells us, when it is appropriate and how its limitations affect interpretation. Formulas are included where they support understanding, while Python and Excel are used to complete the calculations.

## Course Content

### Band 4: Statistical Foundations

Introduces the core methods used to summarise numerical and categorical data.

- **STATS-1:** Mean, median, mode and rolling mean
- **STATS-2:** Minimum, maximum and range
- **STATS-3:** Counts, category frequencies and missing values

### Band 5: Distributions and Spread

Explores how observations are distributed and how variation can be measured and presented.

- **STATS-4:** Frequency distributions
- **STATS-5:** Percentiles and quartiles
- **STATS-6:** Bar charts and histograms
- **STATS-7:** Standard deviation
- **STATS-8:** Range

### Band 6: Comparing Variation and Groups

Introduces methods for comparing variation, summarising groups and monitoring processes.

- **STATS-9:** Variance
- **STATS-10:** Coefficient of variation
- **STATS-11:** Interquartile range
- **STATS-12:** Boxplots
- **STATS-13:** Weighted means
- **STATS-14:** Grouped descriptive statistics
- **STATS-15:** Statistical Process Control charts

### Band 7: Relationships, Time and Impact

Introduces more advanced concepts relating to distribution shape, relationships between variables, time-series patterns and causal interpretation.

- **STATS-16:** Skewness
- **STATS-17:** Kurtosis
- **STATS-18:** Covariance
- **STATS-19:** Correlation matrices
- **STATS-20:** Descriptive statistics for time series
- **STATS-21:** Causal impact analysis

## Learning Approach

Each chapter follows the same structure:

1. Overview
2. Learning objectives
3. Prerequisites
4. Main content
5. Worked example
6. Exercise
7. Reflection
8. Summary
9. Further reading

The notebooks introduce the practical meaning of each method before presenting formulas or code. Learners should focus on understanding the concept, choosing an appropriate method and communicating results responsibly rather than memorising mathematical notation.

## Dataset

The course uses a synthetic NHS admissions dataset containing 5,000 patient records.

The dataset includes:

- Patient demographics
- Admission dates and methods
- Hospital departments
- Length of stay
- Waiting times
- Clinical measures
- Comorbidities
- Previous admissions
- Simulated costs
- Thirty-day readmission status

Some patterns have been deliberately strengthened to make statistical concepts easier to demonstrate.

> **Important:** The dataset is entirely synthetic. It does not contain real patient information and should not be interpreted as representing clinical reference ranges, service performance or NHS benchmarks.

## Software

The notebooks use:

- Python
- Jupyter Notebook or JupyterLab
- pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- statsmodels

An Excel companion workbook is also provided for learners who prefer to complete the calculations using Excel formulas, PivotTables and charts.

## Using the Materials

Learners can begin with the Band that matches their role or PDP objectives.

For each chapter:

1. Review the learning objectives and prerequisites.
2. Read the concept explanation.
3. Run the worked example.
4. Complete the exercise before opening the example solution.
5. Consider the reflection questions in relation to your own role.
6. Use the summary and further reading to consolidate your learning.

## Statistical Principles

The training materials aim to:

- State the assumptions of each method
- Explain when a method is appropriate
- Describe important limitations
- Distinguish statistical significance from practical importance
- Avoid overstating conclusions
- Explain results in language suitable for the intended audience

A calculated result should always be interpreted alongside the data, assumptions, context and analytical question.