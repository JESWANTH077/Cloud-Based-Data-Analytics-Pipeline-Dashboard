import pandas as pd

df = pd.read_excel(r"C:\Users\velug\Downloads\archive (1)\Online Retail.xlsx", engine="openpyxl")

print("Original shape:", df.shape)

# 1. Remove cancelled orders (InvoiceNo starting with 'C')
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
print("After removing cancellations:", df.shape)

# 2. Remove negative or zero quantities (returns/errors)
df = df[df['Quantity'] > 0]
print("After removing negative quantities:", df.shape)

# 3. Remove rows with missing CustomerID (needed for customer-level analysis)
df = df[df['CustomerID'].notnull()]
print("After removing missing CustomerID:", df.shape)

# 4. Remove rows with missing Description
df = df[df['Description'].notnull()]
print("After removing missing Description:", df.shape)

# 5. Fix data types
df['CustomerID'] = df['CustomerID'].astype(int)
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# 6. Add derived columns
df['Revenue'] = df['Quantity'] * df['UnitPrice']
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()

print("\nFinal shape:", df.shape)
print(df.head())

# 7. Save cleaned data
df.to_csv(r"C:\Users\velug\Downloads\archive (1)\cleaned_online_retail.csv", index=False)
print("\nSaved cleaned_online_retail.csv")