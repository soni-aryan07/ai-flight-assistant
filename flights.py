#SerpAPI
import os, json, requests
from dotenv import load_dotenv

load_dotenv(override=True)

def search_flights(departure_code, destination_code, date):
    params = {
        "engine": "google_flights",
        "departure_id": departure_code,
        "arrival_id": destination_code,
        "outbound_date": date,
        "type": 2,                      # one way
        "currency": "EUR",
        "api_key": os.getenv("SERPAPI_API_KEY"),
    }

    r = requests.get("https://serpapi.com/search", params=params, timeout=30)

    if r.status_code != 200:
        print(f"SerpApi returned status {r.status_code}")
        raise RuntimeError("Flight search failed")

    return r.json()

def get_flight_price(departure_code, destination_code, date):
    try:
        data = search_flights(departure_code, destination_code, date)
    except Exception as e:
        print(type(e).__name__)
        return {"found": False, "price": None, "currency": None, "error": "Flight search is unavailable right now"}
    
    options = data.get("best_flights", []) + data.get("other_flights", [])
    options = [o for o in options if "price" in o]     # skip any without a price

    if not options:
        return {"found": False, "price": None, "currency": None}

    cheapest = min(options, key= lambda option: option["price"])
    return {"found": True, "price": cheapest["price"], "currency": "EUR"}


if __name__ == "__main__":
    print(get_flight_price("BER", "HND,NRT", "2027-03-15"))