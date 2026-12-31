import pandas as pd
df = pd.read_csv('indian_ecommerce_sales_raw.csv')
print("Original Shape:", df.shape)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df = df.drop_duplicates()
df = df.drop_duplicates(subset=['order_id'], keep='first')
for col in ['sales', 'profit', 'quantity', 'discount']:
    df[col] = df[col].astype(str).str.replace(r'[₹,]', '', regex=True)
    df[col] = pd.to_numeric(df[col], errors='coerce')
df['order_date'] = pd.to_datetime(df['order_date'], format='mixed', dayfirst=True, errors='coerce')
df = df.dropna(subset=['order_date', 'sales', 'profit']) 
df['city'] = df['city'].fillna('Unknown')
df['payment_mode'] = df['payment_mode'].fillna('Unknown')
df['discount'] = df['discount'].fillna(0)
text_cols = ['city', 'state', 'region', 'category', 'sub_category', 'payment_mode']
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()
df['payment_mode'] = df['payment_mode'].replace('Upi', 'UPI')
df = df[(df['quantity'] > 0) & (df['sales'] > 0)]
df['order_year'] = df['order_date'].dt.year
df['order_month'] = df['order_date'].dt.month_name()
df['order_month_num'] = df['order_date'].dt.month
df['profit_margin_%'] = ((df['profit'] / df['sales']) * 100).round(2)
df.to_csv('cleaned_ecommerce_sales.csv', index=False)

print("\n--- CLEANING COMPLETE ---")
print("Cleaned Shape:", df.shape)
print("\nRemaining Nulls:\n", df.isnull().sum())
print("\nFile saved as: cleaned_ecommerce_sales.csv")