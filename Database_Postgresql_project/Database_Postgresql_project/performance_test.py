import re
import time
import psycopg2

conn = psycopg2.connect(
    dbname="ecommerce_db",
    user="postgres",
    password="Peanut_27",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

def validate_username(username):
    return bool(re.match(r'^[a-zA-Z0-9_]{3,30}$', username))

def vulnerable_query(username, password):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cur.execute(query)
    return cur.fetchall()

def parameterized_query(username, password):
    query = "SELECT * FROM users WHERE username = %s AND password = %s"
    cur.execute(query, (username, password))
    return cur.fetchall()

def validated_query(username, password):
    if not validate_username(username):
        return []
    return parameterized_query(username, password)

def time_it(func, username, password, runs=50):
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        func(username, password)
        end = time.perf_counter()
        times.append((end - start) * 1000)  # convert to milliseconds
    avg = sum(times) / len(times)
    return avg, min(times), max(times)

print("Running 50 iterations per method using a NORMAL login (mstephenson / pass123)...\n")

for name, func in [
    ("Vulnerable (string concat)", vulnerable_query),
    ("Secure (parameterized)", parameterized_query),
    ("Validated + parameterized", validated_query),
]:
    avg, mn, mx = time_it(func, "mstephenson", "pass123")
    print(f"{name:35s} | Avg: {avg:.4f} ms | Min: {mn:.4f} ms | Max: {mx:.4f} ms")

print("\nRunning 50 iterations per method using a MALICIOUS payload...\n")

for name, func in [
    ("Vulnerable (string concat)", vulnerable_query),
    ("Secure (parameterized)", parameterized_query),
    ("Validated + parameterized", validated_query),
]:
    avg, mn, mx = time_it(func, "' OR '1'='1' -- ", "anything")
    print(f"{name:35s} | Avg: {avg:.4f} ms | Min: {mn:.4f} ms | Max: {mx:.4f} ms")