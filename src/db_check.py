import psycopg
from getpass import getpass

password = getpass("Enter PostgreSQL password: ")

try:
    conn = psycopg.connect(
        host="localhost",
        dbname="business_db",
        user="postgres",
        password=password,
        port=5432
    )

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM businesses;")
    result = cur.fetchone()

    print("Total businesses:", result[0])

    cur.execute("SELECT COUNT(*) FROM observations;")
    result = cur.fetchone()

    print("Total observations:", result[0])

    cur.close()
    conn.close()

except Exception as error:
    print("Database connection error:", error)