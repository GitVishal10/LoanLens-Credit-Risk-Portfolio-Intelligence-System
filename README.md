# 🏦 LoanLens — Credit Risk & Portfolio Intelligence System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python) ![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas) ![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi) ![SQL](https://img.shields.io/badge/SQL-Data%20Querying-orange) ![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

> **Analysing 396,000+ loan records to evaluate portfolio health, segment risk tiers, and quantify expected losses — built for data-driven credit risk decisions.**

---

## 📌 Project Overview

LoanLens is an end-to-end credit risk analytics system built on the Lending Club loan dataset. It combines Python-based data processing with a Power BI executive dashboard to answer three core business questions:

- **How is the overall loan portfolio performing?**
- **Which customer segments carry the most risk?**
- **Why are these segments defaulting — and how severe is it?**

---

## 📊 Dashboard Preview

### 1. Portfolio Overview
![Portfolio Overview](Loanlens_page-0001.jpg)
> KPIs: 396K Total Loans | 78.86T Portfolio Value | 13.64 Avg Interest Rate | 77.61K Expected Loss

---

### 2. Risk Segmentation
![Risk Segmentation](Loanlens_page-0002.jpg)
> Default rate analysis across loan grades (A–G), income groups, interest rate bands, home ownership, and loan purpose.

---

### 3. Financial Risk Drivers
![Financial Risk Drivers](Loanlens_page-0003.jpg)
> Deep-dive into DTI, revolving utilization, income correlation, and interest rate vs default probability with a full risk profile summary table.

---

## 🗂️ Project Structure

```
LoanLens/
│
├── (https://www.kaggle.com/datasets/sahilnbajaj/lending-club-loan-data)       # Raw dataset (396K+ records)
├── loan_analysis.py                # Main Python analysis script
├── risk_profile_summary.csv        # Exported risk profile output
├── (https://app.powerbi.com/view?r=eyJrIjoiMzBmZTczYTEtZDM5My00ZjMyLTgxZGMtOGViZjgyNGFmNWMwIiwidCI6ImQwOTg3ZmFhLTlhZWUtNGNmMi1iNmUwLTdjZTE1ZjgwMmIxMyJ9)         # Power BI dashboard file
├── Loanlens_page-0001.jpg          # Dashboard screenshot - Portfolio Overview
├── Loanlens_page-0002.jpg          # Dashboard screenshot - Risk Segmentation
├── Loanlens_page-0003.jpg          # Dashboard screenshot - Financial Risk Drivers
└── README.md
```

---

## ⚙️ Python Analysis Workflow

### Step 1 — Data Validation & Cleaning
- Checked data types, null values, and duplicate records
- Replaced invalid `annual_inc = 0` with `NaN`, filled with median
- Removed financially unrealistic revolving utilization values (`> 150%`)
- Capped extreme income outliers at the **99th percentile**

### Step 2 — Default Flag Engineering
```python
df['default_flag'] = df['loan_status'].apply(lambda x: 1 if x == 'Charged Off' else 0)
```
- Overall default rate calculated across the full portfolio
- Segmented by: **Loan Grade, Interest Rate Band, Income Group**

### Step 3 — Advanced Risk Segmentation
| Segment | Insight |
|---|---|
| Loan Grade | Grade G has ~48% default rate vs Grade A at ~5% |
| Income Group | Lower income groups show significantly higher default rates |
| Interest Rate | Higher rate bands correlate strongly with defaults |
| Home Ownership | RENT and NONE segments show elevated risk |
| Loan Purpose | Small business and moving loans carry highest risk |

### Step 4 — Risk Profile Summary Export
```python
risk_profile = df.groupby('grade').agg(
    total_loan=('loan_amnt', 'count'),
    avg_income=('annual_inc', 'mean'),
    avg_int_rate=('int_rate', 'mean'),
    avg_dti=('dti', 'mean'),
    default_rate=('default_flag', 'mean')
)
risk_profile.to_csv("risk_profile_summary.csv", index=True)
```

---

## 📈 Key Findings

| Metric | Value |
|---|---|
| Total Loans Analysed | 396,000+ |
| Overall Default Rate | 19.61% |
| Total Expected Loss | 77,610 |
| Highest Risk Grade | G (48% default rate) |
| Lowest Risk Grade | A (5.58% default rate) |
| Riskiest Loan Purpose | Small Business |
| Key Risk Drivers | DTI, Revolving Utilization, Interest Rate |

---

## 🛠️ Tech Stack

| Tool | Usage |
|---|---|
| **Python (Pandas, NumPy)** | Data cleaning, validation, risk segmentation |
| **SQL** | Data querying and aggregation logic |
| **Power BI** | Executive dashboard with 3 report pages |
| **Excel** | Supporting data review and exports |

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/LoanLens.git

# 2. Install dependencies
pip install pandas numpy

# 3. Add the dataset to the project folder
# Download: lending_club_loan_two.csv (Kaggle - Lending Club Dataset)

# 4. Run the analysis
python loan_analysis.py

# 5. Open Power BI dashboard
# Open LoanLens_Dashboard.pbix in Power BI Desktop
```

---

## 📋 Dataset

**Source:** Lending Club Loan Dataset (via Kaggle)
**Records:** 396,000+ loan applications
**Key Fields:** `loan_amnt`, `int_rate`, `annual_inc`, `loan_status`, `grade`, `dti`, `revol_util`, `home_ownership`, `purpose`

---

## 👤 Author

**Vishal Salunkhe**
Software Engineer | PHP | MySQL | Data Analytics
📧 Salunkhevishal99@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/vishal-salunkhe-13b724205)

---

> *Built as part of a personal data analytics portfolio to demonstrate end-to-end data processing, risk modelling, and business intelligence capabilities.*
