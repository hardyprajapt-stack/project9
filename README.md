# project9
Python-based Sales Data Analyzer using Pandas, NumPy, Matplotlib, and Seaborn for data cleaning, analysis, visualization, and statistical operations.


# 📊 Sales Data Analyzer – Python Data Analysis Project

A practical **Python-based Sales Data Analysis project** that uses Object-Oriented Programming (OOP), Pandas, NumPy, Matplotlib, and Seaborn to explore, clean, transform, analyze, and visualize sales data.

The project is designed as a reusable `SalesDataAnalyzer` class containing different methods for common **Data Analyst tasks**, including data exploration, cleaning, mathematical calculations, filtering, sorting, grouping, statistical analysis, pivot tables, and visualization.

---

## 📌 Project Overview

The **Sales Data Analyzer** demonstrates how Python can be used to build a reusable data-analysis workflow instead of writing every operation separately.

The project creates a sample sales dataset and then processes it through the `SalesDataAnalyzer` class.

### Main Workflow

```text
📄 Sales CSV
      ↓
📥 Load Data
      ↓
🔍 Explore Data
      ↓
🧹 Clean Data
      ↓
🧮 Mathematical Operations
      ↓
📊 Aggregation
      ↓
📈 Statistical Analysis
      ↓
🔄 Pivot Table
      ↓
🔎 Search / Filter / Sort
      ↓
✂️ Split Data
      ↓
📊 Visualization
      ↓
💡 Sales Insights
```

---

# 🎯 Project Objectives

The main objectives of this project are:

* Learn Python for Data Analysis.
* Practice Object-Oriented Programming.
* Create a reusable data-analysis class.
* Load CSV data using Pandas.
* Explore dataset structure.
* Handle missing values.
* Convert date columns into datetime format.
* Calculate Profit Margin.
* Perform mathematical operations.
* Combine DataFrames.
* Split data into groups.
* Search and filter records.
* Sort data.
* Calculate aggregations.
* Perform statistical analysis.
* Create pivot tables.
* Create sales trend visualizations.
* Create correlation heatmaps.

---

# 🛠️ Technologies Used

| Technology    | Purpose                        |
| ------------- | ------------------------------ |
| 🐍 Python     | Programming and data analysis  |
| 🐼 Pandas     | Data manipulation and analysis |
| 🔢 NumPy      | Numerical operations           |
| 📊 Matplotlib | Data visualization             |
| 📈 Seaborn    | Statistical visualization      |
| 🧱 OOP        | Reusable analysis class        |

---

# 📂 Project Structure

```text
Sales-Data-Analyzer/
│
├── sales_data_analyzer.py
├── sales_data.csv
└── README.md
```

> `sales_data.csv` is generated automatically by the program for demonstration.

---

# 🧱 1. Object-Oriented Programming

The main project is built using a Python class:

```python
class SalesDataAnalyzer:
```

This class contains multiple methods for performing different data-analysis operations.

### Class Structure

```text
SalesDataAnalyzer
│
├── __init__()
├── explore_data()
├── clean_data()
├── mathematical_operations()
├── combine_data()
├── split_data()
├── search_sort_filter()
├── aggregate_functions()
├── statistical_analysis()
├── create_pivot_table()
└── visualize_data()
```

This makes the analysis workflow reusable and organized.

---

# 📥 2. Loading the Dataset

The constructor accepts an optional CSV filepath:

```python
def __init__(self, filepath=None):
```

If a filepath is provided, Pandas loads the CSV:

```python
self.data = pd.read_csv(filepath)
```

The project also uses error handling:

```python
try:
    self.data = pd.read_csv(filepath)
except Exception as e:
    print(f"Error loading data from {filepath}: {e}")
```

This prevents the program from stopping without displaying an error message when the file cannot be loaded.

---

# 📄 3. Sample Sales Dataset

The project creates a dummy sales dataset for demonstration.

### Columns

| Column  | Description            |
| ------- | ---------------------- |
| Date    | Sales transaction date |
| Region  | Sales region           |
| Product | Product identifier     |
| Sales   | Sales amount           |
| Profit  | Profit amount          |

Example regions:

```text
East
West
Central
```

Example products:

```text
A
B
C
```

The dataset contains 10 sample records.

---

# 🔍 4. Data Exploration

The `explore_data()` method provides basic information about the dataset.

### First Rows

```python
self.data.head()
```

### Dataset Information

```python
self.data.info()
```

### Statistical Summary

```python
self.data.describe()
```

This provides an initial understanding of:

* Dataset structure
* Columns
* Data types
* Number of records
* Numerical statistics

---

# 🧹 5. Data Cleaning

The `clean_data()` method handles missing values and date conversion.

## Fill Missing Values

```python
self.data.fillna(0, inplace=True)
```

Missing values are initially replaced with `0`.

---

## Date Conversion

If the `Date` column exists:

```python
self.data['Date'] = pd.to_datetime(
    self.data['Date'],
    errors='coerce'
)
```

This converts the Date column into Pandas datetime format.

Invalid date values are converted to `NaT`.

The project then fills resulting missing dates with:

```python
pd.to_datetime('1900-01-01')
```

---

# 🧮 6. Mathematical Operations

The project calculates a new column called:

```text
ProfitMargin
```

Formula:

```text
Profit Margin = (Profit / Sales) × 100
```

Python implementation:

```python
self.data['ProfitMargin'] = (
    self.data['Profit']
    / self.data['Sales'].replace(0, np.nan)
) * 100
```

The code replaces zero Sales values with `NaN` before division to avoid division-by-zero problems.

Then missing Profit Margin values are filled with `0`.

---

# 🔄 7. Combining Data

The `combine_data()` method combines the current DataFrame with another DataFrame.

```python
self.data = pd.concat(
    [self.data, other_dataframe],
    ignore_index=True
)
```

This demonstrates how multiple datasets can be combined vertically.

### Concept

```text
DataFrame 1
     +
DataFrame 2
     ↓
Combined DataFrame
```

---

# ✂️ 8. Splitting Data

The `split_data()` method divides the dataset into groups based on a selected column.

Example:

```python
analyzer.split_data(
    column_name='Region'
)
```

Internally:

```python
groups = dict(
    tuple(self.data.groupby(column_name))
)
```

For the sample dataset, this can create separate groups such as:

```text
East
West
Central
```

The method returns these groups as a dictionary.

---

# 🔎 9. Search, Sort & Filter

The project combines three common data-analysis operations.

### Filter

```python
filtered = self.data[
    self.data[column_name] == value
]
```

Example:

```python
analyzer.search_sort_filter(
    column_name='Region',
    value='East'
)
```

This returns records where:

```text
Region = East
```

---

### Sort

The dataset is sorted using:

```python
self.data.sort_values(
    by=column_name
)
```

The method returns:

```text
Filtered Data
+
Sorted Data
```

---

# 📊 10. Aggregation Functions

The project calculates numerical aggregations using:

```python
self.data.sum(
    numeric_only=True
)
```

and:

```python
self.data.mean(
    numeric_only=True
)
```

### Aggregations Demonstrated

* Sum
* Mean

These calculations help understand overall numerical performance.

---

# 📈 11. Statistical Analysis

The project calculates:

### Standard Deviation

```python
self.data.std(
    numeric_only=True
)
```

### Variance

```python
self.data.var(
    numeric_only=True
)
```

### Quantiles

```python
self.data.quantile(
    [0.25, 0.5, 0.75],
    numeric_only=True
)
```

### Statistical Concepts

| Metric             | Meaning                         |
| ------------------ | ------------------------------- |
| Mean               | Average value                   |
| Standard Deviation | Measures spread around the mean |
| Variance           | Measures squared variation      |
| 25th Percentile    | Lower quartile                  |
| 50th Percentile    | Median                          |
| 75th Percentile    | Upper quartile                  |

---

# 🔄 12. Pivot Table

The project creates a Pandas pivot table:

```python
pd.pivot_table(
    self.data,
    index=index,
    values=values,
    aggfunc=aggfunc
)
```

Example:

```python
analyzer.create_pivot_table(
    index='Region',
    values='Sales',
    aggfunc='sum'
)
```

This calculates total sales for each region.

Conceptually:

```text
Region
  ↓
East     → Total Sales
West     → Total Sales
Central  → Total Sales
```

---

# 📊 13. Data Visualization

The project creates two main visualizations.

---

## 📈 Sales Trend Over Time

The project creates a line chart using:

```python
plt.plot(
    self.data['Date'],
    self.data['Sales'],
    marker='o'
)
```

Chart components:

* X-axis → Date
* Y-axis → Sales
* Line → Sales movement over time

Title:

```text
Sales Trend Over Time
```

This visualization helps examine how sales values change across dates.

---

# 🔥 14. Correlation Heatmap

The project selects numerical columns:

```python
numeric_cols = self.data.select_dtypes(
    include=np.number
)
```

Then calculates their correlation:

```python
numeric_cols.corr()
```

Finally, Seaborn displays the result:

```python
sns.heatmap(
    numeric_cols.corr(),
    annot=True,
    cmap="coolwarm"
)
```

The heatmap helps visualize relationships between numerical variables such as:

```text
Sales
Profit
ProfitMargin
```

---

# 🧪 15. Complete Project Execution

The analyzer is initialized using:

```python
analyzer = SalesDataAnalyzer(
    'sales_data.csv'
)
```

Then the different analysis methods are executed.

```text
explore_data()
       ↓
clean_data()
       ↓
mathematical_operations()
       ↓
aggregate_functions()
       ↓
statistical_analysis()
       ↓
create_pivot_table()
       ↓
visualize_data()
       ↓
search_sort_filter()
       ↓
split_data()
```

---

# 🧑‍💻 16. Example Search

The project searches for the East region:

```python
filtered_data, sorted_data = analyzer.search_sort_filter(
    column_name='Region',
    value='East'
)
```

The filtered records are then displayed:

```python
print(filtered_data.head())
```

---

# ✂️ 17. Example Split

The dataset is split by Region:

```python
split_by_region = analyzer.split_data(
    column_name='Region'
)
```

Then the East group is displayed:

```python
print(
    split_by_region['East'].head()
)
```

---

# 📚 Python Concepts Practiced

This project covers many important Python and Data Analytics concepts.

### Python

* Variables
* Functions
* Classes
* Methods
* Constructor
* Conditional statements
* Exception handling
* Dictionary
* Object creation

### Pandas

```python
pd.read_csv()
pd.DataFrame()
pd.concat()
pd.to_datetime()
pd.pivot_table()
groupby()
sort_values()
fillna()
select_dtypes()
corr()
```

### NumPy

```python
np.random.randint()
np.nan
np.number
```

### Visualization

```python
plt.figure()
plt.plot()
plt.title()
plt.xlabel()
plt.ylabel()
plt.grid()
plt.show()

sns.heatmap()
```

---

# 🧠 Data Analyst Skills Demonstrated

This project provides practical experience with:

```text
📥 Data Loading
     ↓
🔍 Data Exploration
     ↓
🧹 Data Cleaning
     ↓
🧮 Calculations
     ↓
🔄 Data Transformation
     ↓
🔎 Filtering
     ↓
↕️ Sorting
     ↓
📊 Aggregation
     ↓
📈 Statistics
     ↓
🔄 Pivot Analysis
     ↓
📊 Visualization
```

---

# ▶️ How to Run the Project

## Step 1 — Install Python

Check Python:

```bash
python --version
```

---

## Step 2 — Install Required Libraries

Run:

```bash
python -m pip install pandas numpy matplotlib seaborn
```

---

## Step 3 — Save the Python File

Save the project code as:

```text
sales_data_analyzer.py
```

---

## Step 4 — Run the Program

```bash
python sales_data_analyzer.py
```

The program automatically creates:

```text
sales_data.csv
```

and then uses that dataset for analysis.

---

# 📁 Generated Files

After running the program:

```text
sales_data.csv
```

is generated automatically.

The project also displays:

```text
📄 Dataset Information
📊 Statistical Results
📈 Sales Trend Chart
🔥 Correlation Heatmap
🔎 Filtered Data
✂️ Split Data
```

---

# 🚀 Possible Future Improvements

This project can be expanded into a more advanced Sales Analytics system by adding:

* 📊 Sales by Region dashboard
* 🛍️ Product performance analysis
* 💰 Revenue and profit KPIs
* 📈 Monthly/weekly sales trends
* 🏆 Top-performing products
* 🥇 Top-performing regions
* 📉 Loss-making products
* 📊 Interactive Power BI dashboard
* 🗃️ SQL database integration
* 🐼 Advanced Pandas analysis
* 🤖 Sales forecasting
* 📑 Excel reporting
* 📈 Advanced statistical analysis
* 📂 Export analytical reports

---

# 🎯 Portfolio Value

This project demonstrates that Python can be used to create a reusable analytical system rather than only performing one-time calculations.

It combines:

```text
Python
+
OOP
+
Pandas
+
NumPy
+
Data Cleaning
+
Statistics
+
Pivot Tables
+
Filtering
+
Data Visualization
```

This makes it a useful practice project for developing **Python Data Analyst skills**.

---

# 🏁 Conclusion

The **Sales Data Analyzer** project demonstrates an end-to-end Python-based sales analysis workflow.

It covers:

**Load → Explore → Clean → Calculate → Transform → Analyze → Visualize**

The project also introduces **Object-Oriented Programming for Data Analysis**, making the analysis methods reusable through the `SalesDataAnalyzer` class.

---

## 👨‍💻 Project Type

**Python Data Analysis | Sales Analytics | Pandas | NumPy | OOP | Data Visualization | Statistics**

---

⭐ If you found this project useful, consider giving the repository a star!
