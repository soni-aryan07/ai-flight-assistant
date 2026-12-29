from assistant import ask_claude, ERROR_REPLY

tests = [
    {"question": "How much is a ticket from Berlin to Paris?", "price": 750, "cities": ["Paris"]},
    {"question": "How much is a ticket from London to Tokyo?", "price": 1200, "cities": ["Tokyo"]},
    {"question": "How much is a ticket from Berlin to Madrid?", "price": None, "cities": []},
    {"question": "How much is a flight from Berlin to NYC?", "price": 900, "cities": ["New York"]},
    {"question": "price berln to pariss pls", "price": 750, "cities": ["Paris"]},
    {"question": "Was kostet ein Flug von Berlin nach Tokio?", "price": 1000, "cities": ["Tokyo"]},
    {"question": "How much is a ticket to Tokyo?", "price": None, "cities": []},
    {"question": "How much is a ticket from Berlin to Berlin?", "price": None, "cities": []},
    {"question": "What is the capital of France?", "price": None, "cities": []},
]

passed = 0

for test in tests:
    reply, cities = ask_claude([{"role": "user", "content": test["question"]}])

    ok = cities == test["cities"] and reply != ERROR_REPLY
    if test["price"] is not None:
        ok = ok and str(test["price"]) in reply.replace(",", "").replace(".", "")

    if ok:
        passed += 1
    print("PASS" if ok else "FAIL", "|", test["question"], "|", reply)

print(f"{passed} of {len(tests)} passed")