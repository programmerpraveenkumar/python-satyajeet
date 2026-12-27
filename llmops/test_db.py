from sqlalchemy import text
from db import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT VERSION()"))
        print("Connected successfully!")
        print("MySQL Version:", result.scalar())

except Exception as e:
    print("Connection failed:", e)