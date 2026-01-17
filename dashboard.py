import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import os

# 1. SETUP: Create folder for outputs
if not os.path.exists('visualizations'):
    os.makedirs('visualizations')

# 2. LOAD DATA: Use the exact file name
df = pd.read_csv('sales_data (4).csv')

# --- DEBUG CHECK 1: Confirm Data exists ---
print(f"Data Loaded: {len(df)} rows found.")
print("Column Names:", df.columns.tolist())

# 3. FIX DATA TYPES: This solves the 'Empty Graph' issue 90% of the time
# Ensure numbers are actually treated as numbers
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Total_Sales'] = pd.to_numeric(df['Total_Sales'], errors='coerce')

# --- DEBUG CHECK 2: Confirm numbers are valid ---
print("Price column type:", df['Price'].dtype)
if df['Price'].isnull().sum() > 0:
    print(f"WARNING: {df['Price'].isnull().sum()} rows have invalid Price data!")

# 4. STATIC PLOTS (Seaborn)
plt.figure(figsize=(10, 6))
plt.style.use('dark_background')

# Note: Check capitalization of 'Product' and 'Price' exactly as in your CSV
sns.boxplot(data=df, x='Product', y='Price', palette='Set2')
plt.title('Price Distribution by Product')

# CRITICAL: Save BEFORE showing
plt.savefig('visualizations/boxplot_check.png')
print("Static plot saved to visualizations/boxplot_check.png")
plt.show()

# 5. INTERACTIVE PLOT (Plotly) - Fixed 'colorscale' error
fig_sun = px.sunburst(df, 
                      path=['Region', 'Product'], 
                      values='Total_Sales',
                      title='Regional Sales Breakdown',
                      color='Total_Sales', 
                      color_continuous_scale='RdBu', # Corrected parameter
                      template='plotly_dark')

fig_sun.write_html('visualizations/sunburst_dashboard.html')
print("Interactive dashboard saved to visualizations/sunburst_dashboard.html")
fig_sun.show()