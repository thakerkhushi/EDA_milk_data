# Khushi Thaker - Data Scientist: Milk Collection EDA

## 📊 Project Overview
This repository contains a comprehensive **Exploratory Data Analysis (EDA)** of milk collection data from a dairy cooperative. The analysis examines patterns in milk quantity, fat content, farmer contributions, shift-wise collection, and revenue metrics across 2017-2018.

Key insights include:
- Yearly milk collection trends (pie chart)
- Monthly collection amounts and quantities (bar/line charts)
- Shift-wise performance (Morning vs Evening, with t-test)
- Average fat % by animal type (Cow vs Buffalo)
- Top 10 farmers by quantity and amount
- Derived metrics: Revenue per KiloFat, Fat-Adjusted Price

## 📁 Repository Structure
```
khushi_thaker_Data_Scientist_assignment/
├── EDA.py                    # Main EDA script (data cleaning, analysis, visualizations)
├── dataset/
│   └── Sample data for data analysis.xlsx  # Input dataset
├── EDA_Plots/                # Generated visualization PNGs
│   ├── 01_Milk_Collection_pie_chart.png
│   ├── 02_monthly_2017_vs_2018_amount.png
│   ├── 03_monthly_collection_trend.png
│   ├── 05_shift_collection.png
│   ├── 06_avg_fat_by_animal.png
│   ├── 07_top_10_farmers_qty.png
│   └── 08_top_10_farmers_amount.png
└── EDA_report/
    └── Professional_Milk_Collection_EDA_Report.pdf  # Compiled professional report
```

## 🛠️ Requirements
- Python 3.8+
- Pandas (`pip install pandas openpyxl`)
- Matplotlib (`pip install matplotlib`)
- SciPy (`pip install scipy`)
- NumPy (`pip install numpy`)  # Usually included with others

Install dependencies:
```bash
pip install pandas openpyxl matplotlib scipy numpy
```

## 🚀 Quick Start
1. Clone/download the repository.
2. Ensure the dataset Excel file is in `dataset/`.
3. Run the analysis script:
   ```bash
   python EDA.py
   ```
4. View generated plots in `EDA_Plots/`.
5. Check console output for data summaries, outlier counts, t-test p-value, and derived metrics.
6. Open `EDA_report/Professional_Milk_Collection_EDA_Report.pdf` for the full professional report.

## 🔍 Key Analysis Highlights (from EDA.py)
- **Data Shape**: ~[rows, cols] (printed on run)
- **Cleaning**: Date parsing, numeric conversion, drop NaNs
- **Outliers**: IQR method on Qty column
- **Visualizations**: 8 high-DPI PNG charts saved automatically
- **Stats**: T-test on Morning vs Evening shifts (p-value printed)
- **Metrics**:
  | Animal Type | Revenue per KiloFat | Fat-Adjusted Price |
  |-------------|---------------------|--------------------|
  | Cow        | [Value]            | [Value]           |
  | Buffalo    | [Value]            | [Value]           |

## 📈 Screenshots of Key Plots
![Milk Collection Pie Chart](EDA_Plots/01_Milk_Collection_pie_chart.png)
![Monthly Amount](EDA_Plots/02_monthly_2017_vs_2018_amount.png)
![Monthly Trend](EDA_Plots/03_monthly_collection_trend.png)
![Shift Collection](EDA_Plots/05_shift_collection.png)
![Avg Fat by Animal](EDA_Plots/06_avg_fat_by_animal.png)
![Top 10 Farmers Qty](EDA_Plots/07_top_10_farmers_qty.png)
![Top 10 Farmers Amount](EDA_Plots/08_top_10_farmers_amount.png)

## 📝 Author
**Khushi Thaker** - Data Scientist Assignment

## 📄 License
This project is for demonstration purposes.

