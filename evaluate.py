import re
import tools
from assistant import ask_claude, ERROR_REPLY
from datetime import date, timedelta

flight_date = date.today() + timedelta(days=60)

# Fixed prices, so tests are free and always give the same result
FAKE_PRICES = {
    ("BER", "CDG"): 750,
    ("BER", "HND"): 1000,
    ("BER", "JFK"): 900,
    ("LHR", "HND"): 1200,
}

def fake_get_flight_price(departure_code, destination_code, date):
    for dep in departure_code.split(","):
        for dest in destination_code.split(","):
            if (dep, dest) in FAKE_PRICES:
                return {"found": True, "price": FAKE_PRICES[(dep, dest)], "currency": "EUR"}
    return {"found": False, "price": None, "currency": None}

# Swap the real search for the fake one while this file runs
tools.get_flight_price = fake_get_flight_price

tests = [
    {"question": f"How much is a ticket from Berlin to Paris on {flight_date}?", "price": 750, "cities": ["Paris"]},
    {"question": f"How much is a ticket from London to Tokyo on {flight_date}?", "price": 1200, "cities": ["Tokyo"]},
    {"question": f"How much is a ticket from Berlin to Madrid on {flight_date}?", "price": None, "cities": []},
    {"question": f"How much is a flight from Berlin to NYC on {flight_date}?", "price": 900, "cities": ["New York"]},
    {"question": f"price berln to pariss {flight_date} pls", "price": 750, "cities": ["Paris"]},
    {"question": f"Was kostet ein Flug von Berlin nach Tokio am {flight_date}?", "price": 1000, "cities": ["Tokyo"]},
    {"question": "How much is a ticket to Tokyo?", "price": None, "cities": []},
    {"question": f"How much is a ticket from Berlin to Berlin on {flight_date}?", "price": None, "cities": []},
    {"question": "What is the capital of France?", "price": None, "cities": []},
]

passed = 0

for test in tests:
    reply, cities = ask_claude([{"role": "user", "content": test["question"]}])

    numbers = re.findall(r"\d+", reply.replace(",", "").replace(".", ""))

    ok = cities == test["cities"] and reply != ERROR_REPLY
    if test["price"] is not None:
        ok = ok and str(test["price"]) in numbers

    if ok:
        passed += 1
    print("PASS" if ok else "FAIL", "|", test["question"], "|", reply)

print(f"{passed} of {len(tests)} passed")