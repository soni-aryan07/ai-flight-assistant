import json
from database import get_ticket_price

price_function = {
    "name": "get_ticket_price",
    "description": "Get the flight price from departure city to destination_city",
    "parameters": {
        "type": "object",
        "properties": {
            "departure_city": {
                "type": "string",
                "description": "The city the user wants to travel from, as a full English name, e.g. 'New York' instead of 'NYC'."
            },
            "destination_city": {
                "type": "string",
                "description": "The city the user wants to travel to, as a full English name, e.g. 'New York' instead of 'NYC'."
            },

        },
        "required": ["departure_city", "destination_city"],
        "additionalproperties": False
    }
}
tool = [{"type": "function", "function": price_function}]
tool

def handle_tool_calls_and_return_cities(message):
    print(f"Claude asked for {len(message.tool_calls)} tool call(s)")
    responses = []
    cities = []
    for tool_call in message.tool_calls:
        if tool_call.function.name == "get_ticket_price":
            args = json.loads(tool_call.function.arguments)
            departure_city = args.get('departure_city')
            destination_city = args.get('destination_city')
            price_details = get_ticket_price(departure_city, destination_city)

            if price_details["found"]:
                cities.append(destination_city)

            responses.append({
                'role': 'tool',
                'content': json.dumps(price_details),
                'tool_call_id': tool_call.id
            })
    return responses, cities
