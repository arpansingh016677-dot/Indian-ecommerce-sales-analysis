import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('cleaned_ecommerce_sales.csv')
sns.set_theme(style="whitegrid")

total_sales = df['sales'].sum()
total_profit = df['profit'].sum()
total_orders = df['order_id'].nunique()
avg_order_value = total_sales / total_orders
overall_margin = (total_profit / total_sales) * 100

print("========= KEY BUSINESS KPIs =========")
print(f"Total Sales       : ₹{total_sales:,.2f}")
print(f"Total Profit      : ₹{total_profit:,.2f}")
print(f"Profit Margin     : {overall_margin:.2f}%")
print(f"Total Orders      : {total_orders}")
print(f"Avg Order Value   : ₹{avg_order_value:,.2f}")
print("=====================================\n")

monthly_sales = df.groupby(['order_month_num', 'order_month'])['sales'].sum().reset_index()
monthly_sales = monthly_sales.sort_values('order_month_num')

plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly_sales, x='order_month', y='sales', marker='o', color='#1f77b4', linewidth=2.5)
plt.title('Monthly Sales Trend (Festive Season Spike)', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Total Sales (₹)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('1_monthly_sales_trend.png', dpi=300)
plt.show()

cat_summary = df.groupby('category')[['sales', 'profit']].sum().reset_index()
cat_melted = cat_summary.melt(id_vars='category', var_name='Metric', value_name='Amount')

plt.figure(figsize=(9, 5))
sns.barplot(data=cat_melted, x='category', y='Amount', hue='Metric', palette=['#2b5c8f', '#e76f51'])
plt.title('Category-wise Sales vs Profit', fontsize=14, fontweight='bold')
plt.xlabel('Category')
plt.ylabel('Amount (₹)')
plt.tight_layout()
plt.savefig('2_category_sales_vs_profit.png', dpi=300)
plt.show()

discount_profit = df.groupby('discount')['profit'].mean().reset_index()

plt.figure(figsize=(9, 5))
colors = ['#2a9d8f' if x >= 0 else '#e63946' for x in discount_profit['profit']]
sns.barplot(data=discount_profit, x='discount', y='profit', palette=colors, hue='discount', legend=False)
plt.axhline(0, color='black', linewidth=1, linestyle='--')
plt.title('Impact of Discount (%) on Average Profit', fontsize=14, fontweight='bold')
plt.xlabel('Discount (%)')
plt.ylabel('Average Profit per Order (₹)')
plt.tight_layout()
plt.savefig('3_discount_vs_profit.png', dpi=300)
plt.show()

top_cities = df[df['city'] != 'Unknown'].groupby('city')['sales'].sum().nlargest(10).reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(data=top_cities, x='sales', y='city', palette='viridis', hue='city', legend=False)
plt.title('Top 10 Cities by Total Sales', fontsize=14, fontweight='bold')
plt.xlabel('Total Sales (₹)')
plt.ylabel('City')
plt.tight_layout()
plt.savefig('4_top_10_cities.png', dpi=300)
plt.show()

pay_counts = df[df['payment_mode'] != 'Unknown']['payment_mode'].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(pay_counts, labels=pay_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
plt.title('Orders by Payment Mode', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('5_payment_mode_split.png', dpi=300)
plt.show()

print("Saare 5 charts PNG format mein save ho gaye hain!")