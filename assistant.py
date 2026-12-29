from config import anthropic, MODEL
from tools import tool, handle_tool_calls_and_return_cities
from media import artist, talker
from datetime import date

ERROR_REPLY = "Sorry, I can't answer right now. Please try again in a few minutes."

SYSTEM_PROMPT = """
You are a helpful assistant for an airline called JetFly.
Give short, courteous answers. No more than 1 sentence.
Always be accurate. If you do not know the answer to something, say so.
Use your tool to look up ticket prices. Never guess a price.
Only look up prices for the user's latest question. Do not repeat earlier lookups.
You can only look up prices. You cannot make bookings, and you must never offer one or say that one was made.
"""


def ask_claude(history):
    today = f"\nToday's date is {date.today()}."
    messages = [{'role': 'system', 'content': SYSTEM_PROMPT + today}] + history
    cities = []

    try:
        response = anthropic.chat.completions.create(model=MODEL, messages=messages, tools=tool)

        while response.choices[0].finish_reason == "tool_calls":
            message = response.choices[0].message
            responses, new_cities = handle_tool_calls_and_return_cities(message)
            cities.extend(new_cities)
            messages.append(message)
            messages.extend(responses)
            response = anthropic.chat.completions.create(model=MODEL, messages=messages, tools=tool)

        reply = response.choices[0].message.content
    except Exception as e:
        print(f"Claude failed: {e}")
        reply = ERROR_REPLY
        cities = []

    return reply, cities


def chat(history):
    history = [{'role': h['role'], 'content': h['content']} for h in history]
    image = None

    reply, cities = ask_claude(history)      # job 1 happens here
    history += [{"role": "assistant", "content": reply}]

    try:
        voice = talker(reply)
    except Exception as e:
        print(f"Voice failed: {e}")
        voice = None
    
    if cities:
        try:
            image = artist(cities[0])
        except Exception as e:
            print(f"Image failed: {e}")
            image = None

    return history, voice, image
