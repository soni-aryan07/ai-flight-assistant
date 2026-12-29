import re
from assistant import ask_claude
from flights import get_flight_price

live_tests = [
    {"question": "How much is a flight from Berlin to Tokyo on 15 March 2027?",
     "search": ("BER", "HND,NRT", "2027-03-15")},
    {"question": "price berln to pariss 15 march 2027 pls",
     "search": ("BER", "CDG,ORY", "2027-03-15")},
    {"question": "Was kostet ein Flug von Berlin nach Madrid am 15. März 2027?",
     "search": ("BER", "MAD", "2027-03-15")},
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