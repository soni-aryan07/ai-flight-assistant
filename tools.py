import json
from flights import get_flight_price

price_function = {
    "name": "get_flight_price",
    "description": "Get the cheapest one-way flight price in EUR for a given date. If the user has not given a departure city, a destination or a date, ask for it instead of guessing.",
    "parameters": {
        "type": "object",
        "properties": {
            "destination_city": {
                "type": "string",
                "description": "The city the user wants to travel to, as a full English name, e.g. 'New York' instead of 'NYC'."
            },
            "departure_code": {
                "type": "string",
                "description": "IATA airport code of the departure city, e.g. 'BER' for Berlin. If the city has several airports, separate them with commas and no spaces, e.g. 'LHR,LGW,STN' for London."
            },
            "destination_code": {
                "type": "string",
                "description": "IATA airport code of the destination city, e.g. 'CDG'. If the city has several airports, separate them with commas and no spaces, e.g. 'HND,NRT' for Tokyo."
            },
            "date": {
                "type": "string",
                "description": "The departure date in the format YYYY-MM-DD, e.g. '2027-03-15'. It must be today or later."
            }
        },
        "required": ["destination_city", "departure_code", "destination_code", "date"],
        "additionalProperties": False
    }
}
tool = [{"type": "function", "function": price_function}]

def handle_tool_calls_and_return_cities(message):
    print(f"Claude asked for {len(message.tool_calls)} tool call(s)")
    responses = []
    cities = []
    for tool_call in message.tool_calls:
        if tool_call.function.name == "get_flight_price":
            args = json.loads(tool_call.function.arguments)
            departure_code = args.get('departure_code')
            destination_code = args.get('destination_code')
            destination_city = args.get('destination_city')
            date = args.get('date')
            
            print(f"Searching flights: {args}")
            price_details = get_flight_price(departure_code, destination_code, date)

            if price_details["found"]:
                cities.append(destination_city)

            responses.append({
                'role': 'tool',
                'content': json.dumps(price_details),
                'tool_call_id': tool_call.id
            })
    return responses, cities
