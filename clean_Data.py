import pandas as pd
print("Loadin raw dataset...")
df = pd.read_csv("D:/Data Analyst projects/online_retail.csv")
print(f"Original shap: {df.shape}")

print("\n Auditing missing values...")
print(df.isnull().sum())
print("\n Executing data cleaning pipeline...")

# 1. Force a deep copy right at the start to separate the memory completely
df_cleaned = df[~df['InvoiceNo'].astype(str).str.startswith('C')].copy()
df_cleaned = df_cleaned[(df_cleaned['Quantity'] > 0) & (df_cleaned['UnitPrice'] > 0)].copy()
df_cleaned = df_cleaned.dropna(subset=['CustomerID', 'Description', 'StockCode']).copy()

# 2. Force clean the columns using regex to target ALL standard & invisible spaces
df_cleaned['StockCode'] = df_cleaned['StockCode'].astype(str).str.replace(r'^\s+|\s+$', '', regex=True)
df_cleaned['Description'] = df_cleaned['Description'].astype(str).str.replace(r'^\s+|\s+$', '', regex=True)

# 3. Quick verification printout
print("Rows ending in spaces now:", df_cleaned['Description'].str.endswith(' ').sum())
#step 4 Create total revenue column
df_cleaned['Revenue'] = df_cleaned['Quantity'] * df_cleaned['UnitPrice']
print(f"\n✅ Cleaning complete! New dataset shape: {df_cleaned.shape}")
print(f"Total Unique Customers: {df_cleaned['CustomerID'].nunique()}")

#step 5 export date to a new csv file 
df_cleaned.to_csv('online_retail__cleaned.csv',index=False)
print("💾 Cleaned data saved as 'online_retail__cleaned.csv'")
