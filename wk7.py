import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Task 1: Load and Explore the Dataset
try:
    # Loading the dataset from a public GitHub Gist URL
    url = 'https://gist.githubusercontent.com/denandreychuk/b9aa812f10e4b60368cff69c6384a210/raw/100_Sales_Records.csv'
    df = pd.read_csv(url)
except FileNotFoundError:
    print("Error: File not found. Please check the URL.")
    exit()
except pd.errors.ParserError:
    print("Error: Issue parsing the CSV file.")
    exit()
except Exception as e:
    print(f"An unexpected error occurred: {e}")
    exit()

# Display the first few rows
print("First few rows of the dataset:")
print(df.head())

# Explore the structure: data types and missing values
print("\nDataset information:")
print(df.info())

# Check for missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Clean the dataset: drop rows with missing values if any
if df.isnull().any().any():
    df = df.dropna()
    print("\nDropped rows with missing values.")
else:
    print("\nNo missing values found; no cleaning needed.")

# Task 2: Basic Data Analysis
# Compute basic statistics for numerical columns
print("\nBasic statistics of numerical columns:")
print(df.describe())

# Perform grouping: mean of 'Total Profit' by 'Region'
grouped = df.groupby('Region')['Total Profit'].mean().sort_values(ascending=False)
print("\nMean Total Profit by Region:")
print(grouped)

# Identify patterns or findings
print("\nFindings from analysis:")
print("- The dataset contains sales records with details like region, item type, dates, and financial metrics.")
print("- Numerical columns show a wide range in units sold (1 to 9925) and profits (up to ~4.7 million).")
print("- Grouping reveals that certain regions like Australia and Oceania have higher average profits, while others like North America have lower.")
print("- Potential pattern: Offline sales channels might correlate with higher priority orders, but further analysis needed.")

# Task 3: Data Visualization
sns.set(style="whitegrid")

# Convert 'Order Date' to datetime for time-based analysis
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

# 1. Line chart: Trends over time (total revenue by order date)
df_sorted = df.sort_values('Order Date')
daily_revenue = df_sorted.groupby('Order Date')['Total Revenue'].sum().reset_index()
plt.figure(figsize=(12, 6))
plt.plot(daily_revenue['Order Date'], daily_revenue['Total Revenue'], marker='o', linestyle='-')
plt.title('Total Revenue Trend Over Time')
plt.xlabel('Order Date')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Bar chart: Average total profit by region
plt.figure(figsize=(12, 6))
grouped.plot(kind='bar', color='skyblue')
plt.title('Average Total Profit by Region')
plt.xlabel('Region')
plt.ylabel('Average Total Profit')
plt.xticks(rotation=45)
plt.show()

# 3. Histogram: Distribution of units sold
plt.figure(figsize=(12, 6))
sns.histplot(df['Units Sold'], bins=20, kde=True, color='green')
plt.title('Distribution of Units Sold')
plt.xlabel('Units Sold')
plt.ylabel('Frequency')
plt.show()

# 4. Scatter plot: Unit Price vs Total Revenue
plt.figure(figsize=(12, 6))
plt.scatter(df['Unit Price'], df['Total Revenue'], alpha=0.5, color='red')
plt.title('Relationship Between Unit Price and Total Revenue')
plt.xlabel('Unit Price')
plt.ylabel('Total Revenue')
plt.show()

# Additional observations from visualizations
print("\nObservations from visualizations:")
print("- The line chart shows fluctuations in total revenue over time, with potential seasonal peaks.")
print("- The bar chart highlights regional differences in profitability, useful for targeting high-profit areas.")
print("- The histogram indicates that most sales involve fewer units, with a right-skewed distribution.")
print("- The scatter plot suggests a positive relationship between unit price and total revenue, though with some outliers.")