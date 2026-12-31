import sqlite3
import pandas as pd

df = pd.read_csv('cleaned_ecommerce_sales.csv')

conn = sqlite3.connect('ecommerce.db')
df.to_sql('ecommerce_sales', conn, if_exists='replace', index=False)

with open('analysis_queries.sql', 'r', encoding='utf-8') as file:
    sql_script = file.read()

queries = [q.strip() for q in sql_script.split(';') if q.strip()]

for i, query in enumerate(queries, start=1):

    if 'SELECT' not in query.upper():
        continue
    print(f"\n================ QUERY {i} ================")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

conn.close()
print("\nSaari SQL queries successfully run ho gayi!")