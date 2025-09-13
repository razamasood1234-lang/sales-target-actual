# Step 1: Create Sample Data Files
import pandas as pd

# Create Reference Data: Monthly Targets for each Product Category
target_data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Electronics_Target': [12000, 12500, 13000, 13500, 14000, 14500],
    'Clothing_Target': [8000, 8500, 7800, 9000, 9500, 10000],
    'Furniture_Target': [5000, 5200, 5400, 5600, 5800, 6000]
}
df_targets = pd.DataFrame(target_data)
df_targets.to_csv('targets.csv', index=False)
print("Reference file 'targets.csv' created!")

# Create User Data: Actual Monthly Sales for each Product Category
sales_data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Electronics_Actual': [11800, 12700, 11500, 14000, 14200, 15000],
    'Clothing_Actual': [8100, 8300, 8000, 8800, 9900, 10500],
    'Furniture_Actual': [4900, 5300, 5500, 5400, 6000, 5900]
}
df_sales = pd.DataFrame(sales_data)
df_sales.to_csv('sales_actual.csv', index=False)
print("User file 'sales_actual.csv' created!")

# Let's also create a second, slightly different user file to test the "selectable" part later.
sales_data_2 = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Electronics_Actual': [12500, 12000, 14000, 13000, 13800, 14200],
    'Clothing_Actual': [7800, 8200, 9000, 9200, 9100, 9700],
    'Furniture_Actual': [5100, 4900, 5800, 5700, 5600, 6200]
}
df_sales_2 = pd.DataFrame(sales_data_2)
df_sales_2.to_csv('sales_actual_2.csv', index=False)
print("Second user file 'sales_actual_2.csv' created!")