import sqlite3

ticket_prices = {
    'berlin': {'london':799 ,'paris': 750, 'new york': 900, 'tokyo': 1000 },
    'london': {'berlin':799 ,'paris': 550, 'new york': 600, 'tokyo': 1200 },
    'paris': {'london':550 ,'berlin': 750, 'new york': 800, 'tokyo': 1300 },
    'new york': {'london':600 ,'paris': 800, 'berlin': 900, 'tokyo': 1100 },
    'tokyo': {'london':1200 ,'paris': 1300, 'new york': 1100, 'berlin': 1000 }
}

DB = "prices.db"
with sqlite3.connect(DB) as conn:
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS prices (departure_city TEXT, destination_city TEXT, price REAL, PRIMARY KEY (departure_city, destination_city))")
    conn.commit()

def set_ticket_price(departure, destination, price):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO prices (departure_city, destination_city, price) VALUES (?, ?, ?) ON CONFLICT(departure_city, destination_city) DO UPDATE SET price = ?",
                       (departure.lower(), destination.lower(), price, price))
        conn.commit()

with sqlite3.connect(DB) as conn:
    cusrsor = conn.cursor()
    cursor.execute('SELECT * FROM prices')
    rows = cursor.fetchall()

    for row in rows:
        print(row)

for dep, des in ticket_prices.items():
    for des, price in des.items():
        set_ticket_price(dep, des, price)

def get_ticket_price(departure_city, destination_city):
    print(f"Tool called to check the ticket price from {departure_city} to {destination_city}")
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT price FROM prices WHERE departure_city= ? AND destination_city= ?", (departure_city.lower(), destination_city.lower()))
        result = cursor.fetchone()

        if not result:
            return {"found": False, "price": None, "currency": None}

        return {"found": True, "price": result[0], "currency": "USD"}