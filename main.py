import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/sales_data.csv")

# Clean data
df.fillna(0, inplace=True)
df.drop_duplicates(inplace=True)

# Analysis
total_sales = df['Total_Sales'].sum()
sales_by_product = df.groupby('Product')['Total_Sales'].sum()

print("Total Sales:", total_sales)
print("Sales by Product:")
print(sales_by_product)

# Bar Chart
plt.figure()
sales_by_product.plot(kind='bar')
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")
plt.close()

# Pie Chart
plt.figure()
sales_by_product.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/pie_chart.png")
plt.close()

print("Charts saved in visualizations folder")
