# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Define the Class
class SalesDataAnalyzer:
    def __init__(self, filepath=None):
        """Constructor: Load CSV file into DataFrame"""
        self.data = None
        if filepath:
            try:
                self.data = pd.read_csv(filepath)
                print(f"Data loaded successfully from {filepath}!")
            except Exception as e:
                print(f"Error loading data from {filepath}: {e}")
        else:
            print("No filepath provided. Please load data using another method or provide a filepath.")

    # The __del__ method is generally not needed in Python for resource management
    # due to automatic garbage collection, so it's removed for simplicity.
    # If specific cleanup is required, it's better handled explicitly.

    # Step 3: Data Exploration
    def explore_data(self):
        """Explore dataset structure"""
        if self.data is not None and not self.data.empty:
            print("\n--- Head ---")
            print(self.data.head())
            print("\n--- Info ---")
            print(self.data.info())
            print("\n--- Describe ---")
            print(self.data.describe())
        else:
            print("No data to explore. Please load data first.")

    # Step 4: Data Cleaning
    def clean_data(self):
        """Handle missing values and type conversions"""
        if self.data is not None and not self.data.empty:
            self.data.fillna(0, inplace=True)
            if 'Date' in self.data.columns:
                # Attempt to convert to datetime, coercing errors to NaT
                self.data['Date'] = pd.to_datetime(self.data['Date'], errors='coerce')
                # Fill NaT values if any result from conversion errors
                self.data.fillna({'Date': pd.to_datetime('1900-01-01')}, inplace=True) # Example fill for NaT dates
            print("Data cleaned successfully!")
        else:
            print("No data to clean. Please load data first.")

    # Step 5: Mathematical Operations
    def mathematical_operations(self):
        """Perform mathematical operations"""
        if self.data is not None and not self.data.empty:
            if 'Profit' in self.data.columns and 'Sales' in self.data.columns:
                # Ensure 'Sales' column is not zero to avoid division by zero
                self.data['ProfitMargin'] = (self.data['Profit'] / self.data['Sales'].replace(0, np.nan)) * 100
                self.data['ProfitMargin'].fillna(0, inplace=True) # Fill NaN from division by zero with 0
            print("Mathematical operations applied!")
        else:
            print("No data to apply mathematical operations. Please load data first.")

    # Step 6: Combine & Split Data
    def combine_data(self, other_dataframe):
        """Combine with another DataFrame"""
        if self.data is not None and other_dataframe is not None and not other_dataframe.empty:
            self.data = pd.concat([self.data, other_dataframe], ignore_index=True)
            print("Data combined successfully!")
        else:
            print("Cannot combine data. Either current data is empty, or other_dataframe is invalid.")

    def split_data(self, column_name):
        """Split DataFrame based on column values"""
        if self.data is not None and not self.data.empty and column_name in self.data.columns:
            groups = dict(tuple(self.data.groupby(column_name)))
            print(f"Data split by '{column_name}'. Number of groups: {len(groups)}")
            return groups
        else:
            print("Cannot split data. Either data is empty or column does not exist.")
            return None

    # Step 7: Search, Sort, Filter
    def search_sort_filter(self, column_name, value):
        """Search, sort, and filter"""
        if self.data is not None and not self.data.empty and column_name in self.data.columns:
            filtered = self.data[self.data[column_name] == value]
            sorted_data = self.data.sort_values(by=column_name)
            print(f"Filtered data for '{column_name}' == '{value}'. Shape: {filtered.shape}")
            print(f"Data sorted by '{column_name}'. Shape: {sorted_data.shape}")
            return filtered, sorted_data
        else:
            print("Cannot search, sort, or filter. Either data is empty or column does not exist.")
            return None, None

    # Step 8: Aggregation & Statistics
    def aggregate_functions(self):
        """Apply aggregation functions"""
        if self.data is not None and not self.data.empty:
            print("\n--- Sum ---")
            print(self.data.sum(numeric_only=True))
            print("\n--- Mean ---")
            print(self.data.mean(numeric_only=True))
        else:
            print("No data to aggregate. Please load data first.")

    def statistical_analysis(self):
        """Perform statistical computations"""
        if self.data is not None and not self.data.empty:
            print("\n--- Standard Deviation ---")
            print(self.data.std(numeric_only=True))
            print("\n--- Variance ---")
            print(self.data.var(numeric_only=True))
            print("\n--- Quantiles (0.25, 0.5, 0.75) ---")
            # Apply quantile only to numeric columns to avoid TypeError with strings
            print(self.data.quantile([0.25, 0.5, 0.75], numeric_only=True))
        else:
            print("No data for statistical analysis. Please load data first.")

    # Step 9: Pivot Tables
    def create_pivot_table(self, index, values, aggfunc='sum'):
        """Generate pivot table"""
        if self.data is not None and not self.data.empty:
            try:
                pivot = pd.pivot_table(self.data, index=index, values=values, aggfunc=aggfunc)
                print("\n--- Pivot Table ---")
                print(pivot)
                return pivot
            except Exception as e:
                print(f"Error creating pivot table: {e}")
                return None
        else:
            print("No data to create pivot table. Please load data first.")
            return None

    # Step 10: Visualization
    def visualize_data(self):
        """Create visualizations"""
        if self.data is not None and not self.data.empty:
            # Line plot of Sales over Date
            if 'Date' in self.data.columns and 'Sales' in self.data.columns and pd.api.types.is_datetime64_any_dtype(self.data['Date']):
                plt.figure(figsize=(10,5))
                plt.plot(self.data['Date'], self.data['Sales'], marker='o')
                plt.title("Sales Trend Over Time")
                plt.xlabel("Date")
                plt.ylabel("Sales")
                plt.grid(True)
                plt.show()
            else:
                print("Cannot create Sales Trend plot: 'Date' and/or 'Sales' columns are missing or 'Date' is not datetime type.")

            # Seaborn heatmap of correlations for numeric columns
            numeric_cols = self.data.select_dtypes(include=np.number)
            if not numeric_cols.empty and numeric_cols.shape[1] > 1:
                plt.figure(figsize=(8,6))
                sns.heatmap(numeric_cols.corr(), annot=True, cmap="coolwarm")
                plt.title("Correlation Heatmap")
                plt.show()
            else:
                print("Cannot create Correlation Heatmap: Not enough numeric columns for correlation.")
        else:
            print("No data to visualize. Please load data first.")





# Create a dummy CSV file for demonstration
import pandas as pd
import numpy as np

data = {
    'Date': pd.to_datetime(pd.date_range(start='2023-01-01', periods=10, freq='D')),
    'Region': ['East', 'West', 'East', 'Central', 'West', 'East', 'Central', 'West', 'East', 'Central'],
    'Product': ['A', 'B', 'A', 'C', 'B', 'A', 'C', 'B', 'A', 'C'],
    'Sales': np.random.randint(50, 200, 10),
    'Profit': np.random.randint(10, 80, 10)
}
df_sales = pd.DataFrame(data)
df_sales.to_csv('sales_data.csv', index=False)
print("Dummy 'sales_data.csv' created successfully!")



# Instantiate the SalesDataAnalyzer class and use its methods

# Create an instance of the analyzer with the dummy CSV file
analyzer = SalesDataAnalyzer('sales_data.csv')

# Explore the data
analyzer.explore_data()

# Clean the data
analyzer.clean_data()

# Perform mathematical operations
analyzer.mathematical_operations()

# Aggregate functions
analyzer.aggregate_functions()

# Statistical analysis
analyzer.statistical_analysis()

# Create a pivot table
analyzer.create_pivot_table(index='Region', values='Sales', aggfunc='sum')

# Visualize the data
analyzer.visualize_data()

# Example of search, sort, filter
filtered_data, sorted_data = analyzer.search_sort_filter(column_name='Region', value='East')
if filtered_data is not None:
    print("\n--- Filtered Data (Region == East) ---")
    print(filtered_data.head())

# Example of split data
split_by_region = analyzer.split_data(column_name='Region')
if split_by_region:
    print("\n--- Sample of Split Data (East Region) ---")
    print(split_by_region['East'].head())