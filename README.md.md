# HR Analytics: Employee Attrition Analysis

## Project Overview

An end-to-end data analytics project exploring employee workforce
information and patterns associated with employee attrition. The project
uses Python, PostgreSQL, SQL and Power BI to examine demographics,
departments, job roles, satisfaction, overtime, business travel,
compensation and tenure.

## Business Problem

Employee turnover can affect workforce continuity, organisational
knowledge and recruitment needs. This project provides descriptive
analysis to help HR teams explore where employee exits occur and how
attrition varies across workforce groups and job-related factors.
Observed relationships do not, by themselves, prove causation.

## Project Objectives

-   Measure employee count, employees who left, employees retained and
    attrition rate.
-   Compare workforce distribution across departments, job roles, age
    groups and gender.
-   Explore job satisfaction, environment satisfaction, job involvement,
    relationship satisfaction and work-life balance.
-   Examine attrition by department, job role, age group, business
    travel and overtime.
-   Review compensation and tenure indicators.
-   Present findings through interactive Power BI dashboards.

## Dataset

-   **Dataset:** IBM HR Analytics Employee Attrition & Performance
-   **Source:** [Kaggle
    dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
-   **Records:** 1,470 employees
-   **Original columns:** 35
-   **Columns after preprocessing:** 32
-   **Attrition field:** `attrition` (`Yes` / `No`)

## Tools and Technologies

  Technology            Purpose
  --------------------- -------------------------------------------------------
  Python                Data inspection, preparation and exploratory analysis
  Pandas, NumPy         Data manipulation and numerical operations
  Matplotlib, Seaborn   Data visualisation
  PostgreSQL            Database storage
  SQL                   Data querying and aggregation
  Power BI              Interactive dashboards, KPI cards, charts and slicers

## Project Workflow

1.  Collected and inspected the employee dataset.
2.  Checked missing values and duplicate records.
3.  Removed three constant columns: `EmployeeCount`, `Over18` and
    `StandardHours`.
4.  Prepared a cleaned dataset with 1,470 records and 32 columns.
5.  Imported the cleaned data into PostgreSQL.
6.  Performed employee attrition analysis using SQL.
7.  Built five interactive Power BI dashboard pages.
8.  Summarised descriptive results and HR considerations.

## Power BI Dashboards

### 1. HR Analytics -- Workforce Overview

Shows employee count, employees who left, employees retained, attrition
rate and average monthly income, with charts for attrition distribution,
department, gender and age group.

![Workforce Overview](powerbi/dashboard_screenshots/overview.png)

### 2. Employee Demographics

Explores age, gender, marital status, education field and department
distribution.

![Employee Demographics](powerbi/dashboard_screenshots/demographics.png)

### 3. Job Role & Satisfaction Analysis

Examines job satisfaction, environment satisfaction, job involvement,
work-life balance and relationship satisfaction.

![Job Role and
Satisfaction](powerbi/dashboard_screenshots/job_satisfaction.png)

### 4. Employee Attrition Analysis

Compares attrition across departments, job roles, age groups, business
travel and overtime.

![Employee
Attrition](powerbi/dashboard_screenshots/attrition_analysis.png)

### 5. Compensation & Employee Tenure

Reviews monthly income, years at the company, years in the current role,
salary hike and attrition by monthly income group.

![Compensation and
Tenure](powerbi/dashboard_screenshots/compensation_tenure.png)

## Key Descriptive Results

Values visible in the completed Power BI dashboards:

  Metric                             Value
  ------------------------------- --------
  Total employees                    1,470
  Employees who left                   237
  Employees retained                 1,233
  Overall attrition rate            16.12%
  Average age                         36.9
  Total departments                      3
  Total job roles                        9
  Average monthly income             6,503
  Highest monthly income            19,999
  Average years at company             7.0
  Average years in current role        4.2
  Average salary hike                15.2%

Satisfaction averages shown in the report: job satisfaction 2.73;
environment satisfaction 2.72; job involvement 2.73; work-life balance
2.76; relationship satisfaction 2.71.

These are descriptive results, not evidence that any factor causes
attrition.

## Repository Structure

``` text
HR-Analytics-Employee-Attrition-Analysis/
├── data/
│   └── processed/
│       └── hr_employee_attrition_cleaned.csv
├── notebooks/
│   └── 01_HR_Attrition_Analysis.ipynb
├── sql/
│   └── hr_attrition_analysis.sql
├── powerbi/
│   ├── HR_Analytics_Dashboard.pbix
│   └── dashboard_screenshots/
│       ├── overview.png
│       ├── demographics.png
│       ├── job_satisfaction.png
│       ├── attrition_analysis.png
│       └── compensation_tenure.png
├── docs/
│   └── HR_Analytics_Project_Documentation.docx
└── README.md
```

Adjust filenames to match your actual repository. Do not upload the
`.venv` folder. Check the dataset licence and sharing terms before
uploading a copy of the dataset; if redistribution is not permitted,
include the source link instead.

## Business Considerations

-   Review departments and job roles with higher observed attrition
    counts.
-   Investigate overtime and business-travel patterns alongside employee
    feedback.
-   Consider satisfaction and work-life balance results when reviewing
    retention practices.
-   Compare compensation and tenure patterns while accounting for job
    role and job level.
-   Use the dashboards as decision-support tools, not as the sole basis
    for individual employment decisions.

## Future Enhancements

-   Develop and evaluate an employee attrition prediction model.
-   Build an interactive HR analytics web application.
-   Deploy the analysis using suitable cloud services.
-   Incorporate additional authorised HR information, such as
    exit-interview or engagement-survey data.

## Project Documentation

Detailed documentation: `docs/HR_Analytics_Project_Documentation.docx`

## References

-   [IBM HR Analytics Employee Attrition & Performance --
    Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
-   [Python](https://docs.python.org/3/)
-   [Pandas](https://pandas.pydata.org/docs/)
-   [NumPy](https://numpy.org/doc/)
-   [PostgreSQL](https://www.postgresql.org/docs/)
-   [Power BI](https://learn.microsoft.com/power-bi/)

## Author

**Makineedi Sowmya Sri**

-   GitHub: Add your GitHub profile URL
-   LinkedIn: Add your LinkedIn profile URL
