import re
import tools
from assistant import ask_claude, ERROR_REPLY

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
    {"question": "How much is a ticket from Berlin to Paris on 15 March 2027?", "price": 750, "cities": ["Paris"]},
    {"question": "How much is a ticket from London to Tokyo on 15 March 2027?", "price": 1200, "cities": ["Tokyo"]},
    {"question": "How much is a ticket from Berlin to Madrid on 15 March 2027?", "price": None, "cities": []},
    {"question": "How much is a flight from Berlin to NYC on 15 March 2027?", "price": 900, "cities": ["New York"]},
    {"question": "price berln to pariss 15 march 2027 pls", "price": 750, "cities": ["Paris"]},
    {"question": "Was kostet ein Flug von Berlin nach Tokio am 15. März 2027?", "price": 1000, "cities": ["Tokyo"]},
    {"question": "How much is a ticket to Tokyo?", "price": None, "cities": []},
    {"question": "How much is a ticket from Berlin to Berlin on 15 March 2027?", "price": None, "cities": []},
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