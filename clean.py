import pandas as pd

df = pd.read_csv('retail-sales-raw.csv')
print("Starting:", len(df))

# 1. Duplicate hatao
df = df.drop_duplicates()
print("After duplicate:", len(df))

# 2. Invalid date hatao
df = df[df['date'] != 'invalid-date']
print("After invalid date:", len(df))

# 3. Missing price hatao
df = df.dropna(subset=['unit_price'])
print("After missing price:", len(df))

# 4. Category saaf karo
df['category'] = df['category'].str.strip().str.title()
df['region'] = df['region'].str.strip().str.title()

df = df.sort_values('order_id')
df.to_csv('retail-sales-clean.csv', index=False)
print("Clean file ban gayi! Final:", len(df))