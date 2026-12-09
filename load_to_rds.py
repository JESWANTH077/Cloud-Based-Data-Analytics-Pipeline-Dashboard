import psycopg2
import pandas as pd
from sqlalchemy import create_engine

# --- Connection details ---
DB_HOST = "retail-db.cz2u8w2suqeb.ap-south-1.rds.amazonaws.com"  # paste your endpoint
DB_PORT = "5432"
DB_NAME = "retaildb"
DB_USER = "postgres"
DB_PASSWORD = "Jeswanth9888"  # type it directly here, just for this local script

# --- Build connection string ---
connection_string = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_string)

# --- Load your cleaned CSV ---
print("Reading cleaned_online_retail.csv...")
df = pd.read_csv("cleaned_online_retail.csv")
print("Shape:", df.shape)

# --- Push to RDS as a table ---
print("Uploading to RDS table 'retail_transactions'...")
df.to_sql('retail_transactions', engine, if_exists='replace', index=False)

print("Done! Data loaded into RDS.")