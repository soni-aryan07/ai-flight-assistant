import re
from assistant import ask_claude
from flights import get_flight_price
from datetime import date, timedelta

flight_date = date.today() + timedelta(days=60)

live_tests = [
    {"question": f"How much is a flight from Berlin to Tokyo on {flight_date}?",
     "search": ("BER", "HND,NRT", str(flight_date))},
    {"question": f"price berln to pariss {flight_date} pls",
     "search": ("BER", "CDG,ORY", str(flight_date))},
    {"question": f"Was kostet ein Flug von Berlin nach Madrid am {flight_date}?",
     "search": ("BER", "MAD", str(flight_date))},
]

passed = 0

for test in live_tests:
    expected = get_flight_price(*test["search"])
    reply, cities = ask_claude([{"role": "user", "content": test["question"]}])

    clean_reply = reply.replace(",", "").replace(".", "")
    numbers = re.findall(r"\d+", clean_reply)
    ok = expected["found"] and str(expected["price"]) in numbers

    if ok:
        passed += 1
    print("PASS" if ok else "FAIL", "| expected:", expected["price"], "|", reply)

print(f"{passed} of {len(live_tests)} passed")