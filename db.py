import sqlite3

DB_NAME = "finance.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    cursor = conn.cursor()

    with open("schema.sql", "r") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()

def add_transaction(user_id, amount, category_id, txn_type, date):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (user_id, amount, category_id, txn_type, date)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, amount, category_id, txn_type, date))

    conn.commit()
    conn.close()

def monthly_spend(user_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT strftime('%Y-%m', date), SUM(amount)
        FROM transactions
        WHERE user_id=? AND txn_type='expense'
        GROUP BY 1
    """, (user_id,))

    data = cursor.fetchall()
    conn.close()
    return data

def category_breakdown(user_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.category_name, SUM(t.amount)
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE t.user_id=? AND t.txn_type='expense'
        GROUP BY c.category_name
        ORDER BY SUM(t.amount) DESC
    """, (user_id,))

    data = cursor.fetchall()
    conn.close()
    return data

def top_expenses(user_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT amount, date
        FROM transactions
        WHERE user_id=? AND txn_type='expense'
        ORDER BY amount DESC
        LIMIT 5
    """, (user_id,))

    data = cursor.fetchall()
    conn.close()
    return data