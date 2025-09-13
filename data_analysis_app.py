# data_analysis_app.py
# --- Step 2: Import Libraries and Load Data ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tkinter import Tk, filedialog
import os  # Useful for handling file paths

# Set a style for our plots to make them more visually appealing
sns.set_style("whitegrid")

print("=== Sales Performance Analysis Tool ===")

# 1. Get the User-Selectable File
print("\n1. Please select your sales data CSV file.")
# Create a hidden Tkinter root window
root = Tk()
root.withdraw()  # Hide the main window
# Open a file dialog for the user to select a CSV
file_path = filedialog.askopenfilename(
    title="Select a Sales Data CSV File",
    filetypes=[("CSV files", "*.csv")]  # Only show CSV files
)
root.destroy()  # Destroy the window after selection

# Check if the user actually selected a file or clicked 'Cancel'
if not file_path:
    print("No file selected. Exiting.")
    exit()

# Extract just the file name from the full path for a cleaner display
file_name = os.path.basename(file_path)
print(f"File selected: {file_name}")

# 2. Load the Data into Pandas DataFrames
print("\n2. Loading data...")
try:
    # Load the user-selected file
    df_user = pd.read_csv(file_path)
    # Load the static reference file (must be in the same directory)
    df_reference = pd.read_csv('targets.csv')

    print("✅ Files loaded successfully!")

except FileNotFoundError as e:
    # This will catch if the 'targets.csv' file is missing
    print(f"❌ Error: A required file was not found. {e}")
    exit()
except Exception as e:
    # This will catch any other errors during file loading (e.g., corrupt file)
    print(f"❌ An unexpected error occurred while loading the files: {e}")
    exit()

# 3. Inspect the Loaded Data
print("\n3. First few rows of the Reference Data (Targets):")
print(df_reference.head()) # .head() shows the first 5 rows

print("\nFirst few rows of the User Data (Actual Sales):")
print(df_user.head())

print("\nReference Data Info:")
print(df_reference.info()) # .info() shows column names, data types, and non-null counts

print("\nUser Data Info:")
print(df_user.info())

# Pause here before moving to the next step
input("\nPress Enter to continue to data processing...")

# --- Step 3: Merge and Process the Data ---
print("\n4. Processing the data...")

# Merge the two DataFrames on the common 'Month' column.
# This combines the targets and actuals into a single table for easy calculation.
df_merged = pd.merge(df_reference, df_user, on='Month', how='outer')
print("✅ Data merged successfully on the 'Month' column.")
print("\nFirst look at the merged data:")
print(df_merged)

# Now, let's calculate the variance for each product category.
# We'll create new columns: e.g., 'Electronics_Variance', 'Clothing_Variance', etc.

# Get a list of the product categories from the target columns.
# We assume target columns end with '_Target' and actuals end with '_Actual'.
target_columns = [col for col in df_reference.columns if col.endswith('_Target')]
categories = [col.replace('_Target', '') for col in target_columns] # e.g., ['Electronics', 'Clothing', 'Furniture']

print(f"\nProduct categories identified: {categories}")

# Calculate Variance (Actual Sales - Target Sales) for each category
for category in categories:
    target_col = category + '_Target'
    actual_col = category + '_Actual'
    variance_col = category + '_Variance'
    
    # Check if the necessary columns exist in the merged DataFrame to avoid errors
    if actual_col in df_merged.columns and target_col in df_merged.columns:
        df_merged[variance_col] = df_merged[actual_col] - df_merged[target_col]
        print(f"✅ Calculated {variance_col}")
    else:
        print(f"⚠️  Warning: Could not calculate {variance_col}. Check column names.")

# Calculate Total columns for each month for a summary view
df_merged['Total_Target'] = df_merged[[col for col in df_merged.columns if col.endswith('_Target')]].sum(axis=1)
df_merged['Total_Actual'] = df_merged[[col for col in df_merged.columns if col.endswith('_Actual')]].sum(axis=1)
df_merged['Total_Variance'] = df_merged['Total_Actual'] - df_merged['Total_Target']
print("✅ Calculated Total targets, actuals, and variance.")

# Let's see the final processed DataFrame!
print("\n" + "="*50)
print("FINAL PROCESSED DATA:")
print("="*50)
# Show all columns without truncation
pd.set_option('display.max_columns', None)
print(df_merged)

# We'll also do a quick check: which months did we miss our total target?
print("\n" + "="*50)
print("PERFORMANCE SUMMARY: Months where we missed the overall target")
print("="*50)
# Filter for rows where Total_Variance is negative
months_missed_target = df_merged[df_merged['Total_Variance'] < 0]
if months_missed_target.empty:
    print("🎉 Great job! We met or exceeded the overall target every month.")
else:
    print(months_missed_target[['Month', 'Total_Target', 'Total_Actual', 'Total_Variance']])

# Pause here before moving to visualization
input("\nPress Enter to continue to create visualizations...")

# --- Step 4: Create Visualizations ---
print("\n5. Creating visualizations...")

# Ensure the 'Month' column is ordered correctly for plotting
# This prevents matplotlib from plotting months in alphabetical order (Apr, Feb, Jan...)
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
df_merged['Month'] = pd.Categorical(df_merged['Month'], categories=month_order, ordered=True)
df_merged = df_merged.sort_values('Month')

# 1. TREND LINE CHART: Compare Actual vs. Target for a single category over time.
# Let's choose the first category for this example.
chosen_category = categories[0]  # e.g., 'Electronics'

plt.figure(figsize=(10, 6))  # Create a new figure and set its size

# Plot the Target line
plt.plot(df_merged['Month'], df_merged[chosen_category + '_Target'], 
         marker='o', linewidth=2, label='Target', color='#2E86AB') # Navy blue line

# Plot the Actual line
plt.plot(df_merged['Month'], df_merged[chosen_category + '_Actual'], 
         marker='s', linewidth=2, label='Actual', color='#A23B72') # Maroon line

# Add chart details
plt.title(f'Sales Performance: {chosen_category}', fontsize=16, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Sales ($)')
plt.legend()  # Show the legend to identify the lines
plt.grid(True, alpha=0.3) # Add a light grid for easier reading

# Add value labels on top of each point for clarity
for i, (target, actual) in enumerate(zip(df_merged[chosen_category + '_Target'], df_merged[chosen_category + '_Actual'])):
    plt.annotate(f'{target:.0f}', (df_merged['Month'].cat.codes[i], target), 
                 textcoords="offset points", xytext=(0,10), ha='center', fontsize=8, color='#2E86AB')
    plt.annotate(f'{actual:.0f}', (df_merged['Month'].cat.codes[i], actual), 
                 textcoords="offset points", xytext=(0,-15), ha='center', fontsize=8, color='#A23B72')

plt.tight_layout()  # Adjust layout to prevent clipping of labels
plt.savefig('trend_comparison.png', dpi=300)  # Save the chart as a high-resolution PNG
print("✅ Trend chart saved as 'trend_comparison.png'")
plt.show()  # Display the chart

# 2. VARIANCE BAR CHART: Show performance (Variance) for all categories in a specific month.
# Let's look at the most recent month in the data
chosen_month = df_merged['Month'].iloc[-1] # Gets the last month, e.g., 'Jun'
print(f"\nCreating variance chart for {chosen_month}...")

# Prepare data for the chart: get variances for the chosen month
month_data = df_merged[df_merged['Month'] == chosen_month]
variance_values = [month_data[cat + '_Variance'].values[0] for cat in categories]
variance_colors = ['green' if v >= 0 else 'red' for v in variance_values] # Green for positive, red for negative

plt.figure(figsize=(10, 6))
# Create a bar chart
bars = plt.bar(categories, variance_values, color=variance_colors, alpha=0.7)

# Add chart details
plt.title(f'Sales Variance by Category: {chosen_month}', fontsize=16, fontweight='bold')
plt.xlabel('Product Category')
plt.ylabel('Variance (Actual - Target) ($)')
plt.axhline(y=0, color='black', linestyle='-', linewidth=0.8) # Add a line at zero

# Add value labels on top of each bar
for bar, value in zip(bars, variance_values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + (20 if value >=0 else -40), 
             f'{value:.0f}', ha='center', va='bottom' if value >=0 else 'top', 
             fontweight='bold', color='black' if value >=0 else 'red')

plt.tight_layout()
plt.savefig('variance_barchart.png', dpi=300)
print("✅ Variance bar chart saved as 'variance_barchart.png'")
plt.show()

# 3. TOTAL PERFORMANCE CHART: Show Total Actual vs. Total Target for each month.
plt.figure(figsize=(12, 6))

# Set the position and width for the bars
x_pos = range(len(df_merged['Month']))
bar_width = 0.35

# Plot the Target bars
plt.bar([x - bar_width/2 for x in x_pos], df_merged['Total_Target'], 
        bar_width, label='Total Target', color='#7C9EB2', alpha=0.8)

# Plot the Actual bars
plt.bar([x + bar_width/2 for x in x_pos], df_merged['Total_Actual'], 
        bar_width, label='Total Actual', color='#52528C', alpha=0.8)

# Add chart details
plt.title('Total Sales: Target vs. Actual', fontsize=16, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Total Sales ($)')
plt.xticks(x_pos, df_merged['Month']) # Set the x-axis ticks to be the months
plt.legend()

# Add value labels on top of each bar
for i, (target, actual) in enumerate(zip(df_merged['Total_Target'], df_merged['Total_Actual'])):
    plt.text(i - bar_width/2, target + 100, f'{target:.0f}', ha='center', va='bottom', fontsize=9)
    plt.text(i + bar_width/2, actual + 100, f'{actual:.0f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig('total_performance_barchart.png', dpi=300)
print("✅ Total performance chart saved as 'total_performance_barchart.png'")
plt.show()

print("\n" + "="*60)
print("ANALYSIS COMPLETE! 🎉")

print("="*60)
print("Check your folder for the following chart files:")
print("1. trend_comparison.png - Trends over time for a category")
print("2. variance_barchart.png - Performance breakdown by category")
print("3. total_performance_barchart.png - High-level overview by month")
print("="*60)