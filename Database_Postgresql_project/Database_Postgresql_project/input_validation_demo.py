import re
import psycopg2

conn = psycopg2.connect(
    dbname="ecommerce_db",
    user="postgres",
    password="Peanut_27",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Whitelist validation: only letters, numbers, underscore, 3-30 chars
def validate_username(username):
    return bool(re.match(r'^[a-zA-Z0-9_]{3,30}$', username))

def login_with_validation(username, password, use_parameterized=True):
    if not validate_username(username):
        print(f"\n[BLOCKED by validation] Username rejected: {username!r}")
        return []

    if use_parameterized:
        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        print(f"\nExecuting (parameterized): {query} | Params: {(username, password)}")
        cur.execute(query, (username, password))
    else:
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        print(f"\nExecuting (string concat): {query}")
        cur.execute(query)

    results = cur.fetchall()
    print("Result:", results)
    return results

print("=== Test 1: Normal username, validation + vulnerable query ===")
login_with_validation("mstephenson", "pass123", use_parameterized=False)

print("\n=== Test 2: SQLi payload, validation + vulnerable query ===")
login_with_validation("' OR '1'='1' -- ", "anything", use_parameterized=False)

print("\n=== Test 3: SQLi payload, validation + parameterized query ===")
login_with_validation("mstephenson' -- ", "x", use_parameterized=True)