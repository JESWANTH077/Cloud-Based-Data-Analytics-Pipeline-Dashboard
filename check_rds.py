import psycopg2

DB_HOST = "retail-db.cz2u8w2suqeb.ap-south-1.rds.amazonaws.com"
DB_PORT = "5432"
DB_NAME = "retaildb"
DB_USER = "postgres"
DB_PASSWORD = "Jeswanth9888"

conn = psycopg2.connect(
    host=DB_HOST, port=DB_PORT, dbname=DB_NAME,
    user=DB_USER, password=DB_PASSWORD
)
cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM retail_transactions;")
print("Total rows:", cur.fetchone()[0])

cur.execute("SELECT * FROM retail_transactions LIMIT 3;")
rows = cur.fetchall()
for row in rows:
    print(row)

cur.close()
conn.close()