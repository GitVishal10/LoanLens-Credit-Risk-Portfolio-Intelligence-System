# ==============================
# 1. IMPORT LIBRARIES
# ==============================

import pandas as pd
import numpy as np


# ==============================
# 2. LOAD DATA
# ==============================

df = pd.read_csv("lending_club_loan_two.csv")


# ==============================
# 3. DATA STRUCTURE VALIDATION
# ==============================

df.info()  # Check data types and non-null counts

# Convert loan amount to integer type
df['loan_amnt'] = df['loan_amnt'].astype(int)

# Check for missing values
df.isnull().sum()

# Check for duplicate records
df.duplicated().sum()


# ==============================
# 4. LOGICAL VALIDATIONS
# ==============================

# Loan amount must be positive
df[df['loan_amnt'] <= 0]

# Interest rate must be between 0% and 100%
df[(df['int_rate'] <= 0) | (df['int_rate'] >= 100)]


# ==============================
# 5. HANDLE MISSING VALUES
# ==============================

# Replace annual income = 0 with NaN (invalid financial value)
df.loc[df['annual_inc'] == 0, 'annual_inc'] = np.nan

# Fill missing annual income with median (robust to outliers)
df['annual_inc'].fillna(df['annual_inc'].median(), inplace=True)


# ==============================
# 6. BUSINESS VALIDATION - REVOLVING UTILIZATION
# ==============================

# Check records where revolving utilization is above 150% (financially unrealistic)
df[df['revol_util'] > 150].shape

# Remove unrealistic utilization values
df = df[df['revol_util'] <= 150]

# Fill missing revolving utilization with median
df['revol_util'].fillna(df['revol_util'].median(), inplace=True)


# ==============================
# 7. OUTLIER TREATMENT - ANNUAL INCOME
# ==============================

# Check extremely high income values
df[df['annual_inc'] > 1000000].shape

# Calculate 99th percentile for capping
cap_value = df['annual_inc'].quantile(0.99)

# Cap extreme income values at 99th percentile
df['annual_inc'] = np.where(
    df['annual_inc'] > cap_value,
    cap_value,
    df['annual_inc']
)


# =============================
# 8. Creating default variable
# =============================

# Finding the default value in loan status
df['loan_status'].value_counts()

#creating new column default flag where based on loan status creating flag 1 and o
df['default_flag'] = df['loan_status'].apply(lambda x:1 if x == 'Charged Off' else 0)

#checking flag counts matches with loan status counts
df['default_flag'].value_counts()

#calculating overall default flag rate
default_rate = df['default_flag'].mean()*100

#identifying which grade has high risk and which grade has low risk
#dividing grade to group to identify high risk default. we can identify which grade is safe and riskyest
grade_risk = df.groupby('grade')['default_flag'].mean()*100
print(grade_risk.sort_values())

#default rate by interest rate
#low interst rate low default/ high interest rate higher default
highest_int_rate = df.groupby(pd.qcut(df['int_rate'],5))['default_flag'].mean() * 100
print(highest_int_rate)

#default by income group
#As per income identifying default by dividing in 5 group
#low income higher default / high income low default
df['income_group'] = pd.qcut(df['annual_inc'],5)
def_inc_grp = df.groupby('income_group')['default_flag'].mean()*100
print(def_inc_grp)


#==========================
# Advance Risk Analysis
#==========================

#Check risk by loan amount
df['loan_amt_group'] = pd.qcut(df['loan_amnt'], 5)
loan_amt_risk = df.groupby('loan_amt_group')['default_flag'].mean()*100
print("Risk by loan")
print(loan_amt_risk)

#Risk by home ownership
home_risk = df.groupby('home_ownership')['default_flag'].mean()*100
print("risk by home ownership")
print(home_risk)

#Risk by purpose
purpose_risk = df.groupby('purpose')['default_flag'].mean()*100
print("risk by purpose")
print(purpose_risk)

#Risk profiling summary table
risk_profile = df.groupby('grade').agg(total_loan=('loan_amnt','count'),
                                       avg_income=('annual_inc','mean'),
                                       avg_int_rate=('int_rate','mean'),
                                       avg_dti=('dti','mean'),
                                       default_rate=('default_flag','mean'))

risk_profile['default_rate'] = risk_profile['default_rate'] * 100
print(risk_profile.sort_values(by='default_rate', ascending=False))
risk_profile = risk_profile.sort_values(by='default_rate', ascending=False)
risk_profile.to_csv("risk_profile_summary.csv", index=True)

total_defaults = df['loan_status'].isin(['Charged Off', 'Default']).sum() 
print(total_defaults)
total_loans = len(df)
print(total_loans)
default_rate = (total_defaults / total_loans) * 100
print(default_rate)

#df.to_csv("cleaned_loan_data.csv", index=False, encoding="utf-8-sig")


