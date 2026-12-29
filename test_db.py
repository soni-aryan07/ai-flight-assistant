import sqlite3

with sqlite3.connect("prices.db") as conn:
    cursor = conn.cursor()
    query = "SELECT price FROM prices WHERE departure_city = ? AND destination_city = ?"

    cursor.execute(query, ("berlin", "tokyo"))
    print(cursor.fetchone())

    cursor.execute(query, ("berlin", "atlantis"))
    print(cursor.fetchone())