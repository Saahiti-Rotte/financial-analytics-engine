from db import *

init_db()

# Add categories
conn = connect()
cursor = conn.cursor()

categories = ["Food", "Transport", "Shopping"]
for c in categories:
    cursor.execute("INSERT INTO categories (category_name) VALUES (?)", (c,))

cursor.execute("INSERT INTO users (name) VALUES ('User1')")
conn.commit()
conn.close()

# Add transactions
add_transaction(1, 500, 1, "expense", "2026-04-01")
add_transaction(1, 2000, 2, "expense", "2026-04-02")
add_transaction(1, 1500, 3, "expense", "2026-04-03")

print("Sample data added!")