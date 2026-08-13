import psycopg2

conn = psycopg2.connect(
    dbname="ecommerce_db",
    user="postgres",
    password="Peanut_27",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

def secure_login(username, password):
    query = "SELECT * FROM users WHERE username = %s AND password = %s"
    print("\nExecuting (parameterized):", query, "| Params:", (username, password))
    cur.execute(query, (username, password))
    results = cur.fetchall()
    print("Result:", results)
    return results

print("=== Test 1: Normal login ===")
secure_login("mstephenson", "pass123")

print("\n=== Test 2: SQLi attempt - Auth bypass ===")
secure_login("' OR '1'='1' -- ", "anything")

print("\n=== Test 3: SQLi attempt - Known username bypass ===")
secure_login("mstephenson' -- ", "x")