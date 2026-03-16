import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Simple clean style
plt.style.use("default")

#  CREATE OUTPUT FOLDER

OUTPUT_FOLDER = "EDA_Plots"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# LOAD DATA

file_path = "dataset/Sample data for data analysis.xlsx"
df = pd.read_excel(file_path)
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

print("\nDataset Shape:", df.shape)
print("Dataset duplicate rows:", df.duplicated().sum())
print("\nMissing Values BEFORE cleaning:\n", df.isnull().sum())

#  DATA CLEANING

df["Date"] = pd.to_datetime(df["Date"], errors="coerce") 
df["EntryDt"] = pd.to_datetime(df["EntryDt"], errors="coerce")

numeric_cols = ["Qty", "Fat", "Rate", "Amount", "Kg", "KiloFat"]
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

df = df.dropna()

print("\nMissing Values AFTER cleaning:\n", df.isnull().sum())

df["Year"] = df["Date"].dt.year
df["MonthYear"] = df["Date"].dt.strftime("%b-%Y")
df["MonthPeriod"] = df["Date"].dt.to_period("M")

# 5. OUTLIER DETECTION (IQR METHOD)1.5 times the inner quartile range subtracting from your 1st quartile. 

def detect_outliers_iqr(data, column):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return data[(data[column] < lower) | (data[column] > upper)]

outliers_qty = detect_outliers_iqr(df, "Qty")
print("\nNumber of Qty Outliers:", len(outliers_qty))


#  Milk Collection PIE CHART

yearly_qty = df.groupby("Year")["Qty"].sum()

plt.figure()
plt.pie(
    yearly_qty,
    labels=yearly_qty.index,
    autopct="%1.1f%%",
    startangle=75,
    colors=plt.cm.Blues(np.linspace(0.4, 0.8, len(yearly_qty)))
)
plt.title("Milk Collection Contribution")
plt.legend(title="Year")
plt.savefig(f"{OUTPUT_FOLDER}/01_Milk_Collection_pie_chart.png", dpi=300)
plt.close()

#  MONTHLY AMOUNT (Jan-2017, Feb-2017 style)

monthly_amount = df.groupby("MonthPeriod")["Amount"].sum()
monthly_amount.index = monthly_amount.index.strftime("%b-%Y")

plt.figure(figsize=(12,6))
monthly_amount.plot(kind="bar", color="#1f77b4")

plt.title("Monthly Total Amount")
plt.xlabel("Month-Year")
plt.ylabel("Total Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{OUTPUT_FOLDER}/02_monthly_2017_vs_2018_amount.png", dpi=300)
plt.close()

# MONTHLY TREND (Quantity)

monthly_qty = df.groupby("MonthPeriod")["Qty"].sum()

plt.figure()
monthly_qty.plot(color="#1f77b4", label="Total Quantity")

plt.title("Monthly Milk Collection Trend")
plt.ylabel("Total Quantity")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{OUTPUT_FOLDER}/03_monthly_collection_trend.png", dpi=300)
plt.close()


# SHIFT ANALYSIS

shift_summary = df.groupby("Shift")["Qty"].sum()

plt.figure()
shift_summary.plot(kind="bar", color="#1f77b4", label="Total Quantity")

plt.title("Milk Collection by Shift")
plt.ylabel("Total Quantity")
plt.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_FOLDER}/05_shift_collection.png", dpi=300)
plt.close()

morning = df[df["Shift"] == "M"]["Qty"]
evening = df[df["Shift"] == "E"]["Qty"]
t_stat, p_val = stats.ttest_ind(morning, evening, equal_var=False)
print("\nShift T-test p-value:", p_val)

# COW VS BUFFALO FAT ANALYSIS

fat_summary = df.groupby("Cow/Buff")["Fat"].mean()

plt.figure()
fat_summary.plot(kind="bar", color="#1f77b4", label="Average Fat %")

plt.title("Average Fat by Animal Type")
plt.ylabel("Average Fat %")
plt.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_FOLDER}/06_avg_fat_by_animal.png", dpi=300)
plt.close()

# FARMER-LEVEL CONTRIBUTION ANALYSIS

farmer_summary = df.groupby("Farmer Code")[["Qty", "Amount"]].sum()

# Top 10 by Amount
top10_amount = farmer_summary.sort_values("Amount", ascending=False).head(10)

plt.figure()
top10_amount["Amount"].plot(kind="bar", color="#1f77b4", label="Total Amount")

plt.title("Top 10 Farmers by Amount")
plt.xlabel("Farmer Code")
plt.ylabel("Total Amount")
plt.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_FOLDER}/07_top_10_farmers_qty.png", dpi=300)
plt.close()

# Top 10 by Quantity
top10_qty = farmer_summary.sort_values("Qty", ascending=False).head(10)

plt.figure()
top10_qty["Qty"].plot(kind="bar", color="#1f77b4", label="Total Quantity")

plt.title("Top 10 Farmers by Quantity")
plt.xlabel("Farmer Code")
plt.ylabel("Total Quantity")
plt.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_FOLDER}/08_top_10_farmers_amount.png", dpi=300)
plt.close()

# DERIVED METRICS

df["Revenue_per_KiloFat"] = df["Amount"] / df["KiloFat"]
df["Fat_Adjusted_Price"] = df["Rate"] / df["Fat"]

print("\nDerived Metrics Summary:")
print(df.groupby("Cow/Buff")[["Revenue_per_KiloFat", "Fat_Adjusted_Price"]].mean())


print("\nAll plots saved in folder:", OUTPUT_FOLDER)
print("Professional EDA Analysis Completed Successfully.")