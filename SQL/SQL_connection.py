import os
from pathlib import Path

import mysql.connector
import pandas as pd

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

required_variables = ["MYSQL_DATABASE", "MYSQL_USER", "MYSQL_PASSWORD"]
missing_variables = [name for name in required_variables if not os.getenv(name)]

if missing_variables:
    missing = ", ".join(missing_variables)
    raise RuntimeError(f"Brakuje zmiennych w pliku .env: {missing}")

connection = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "localhost"),
                                     database=os.getenv("MYSQL_DATABASE"),
                                     user=os.getenv("MYSQL_USER"),
                                     password=os.getenv("MYSQL_PASSWORD"))

print(connection.is_connected())

query = """select * from production.categories as c
LEFT JOIN production.products as p on c.category_id = p.category_id 
LEFT JOIN sales.order_items as s on s.product_id = p.product_id
UNION 
select * from production.categories as c
RIGHT JOIN production.products as p on c.category_id = p.category_id 
RIGHT JOIN sales.order_items as s on s.product_id = p.product_id
""" # Zawsze najpierw należy się upewnić w SQL, że nasze zapytanie działa

df = pd.read_sql(query, connection)

connection.close() # zamykamy polaczenie z baza jak mamy juz to co chcemy

print(df)
