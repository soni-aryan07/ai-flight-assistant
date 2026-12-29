from config import anthropic, MODEL
from tools import tool, handle_tool_calls_and_return_cities
from media import artist, talker

system_prompt = """
You are a helpful assistant for an Airline called JetFly.
Give short, courteous answers. No more than 1 sentence.
Always be accurate. If you do not know the answer to something, say so.
And one more thing, when the user gives you the information about departure and 
destination city, afterwards when you provide the price details, also ask if they would like
to proceed with the booking. Important Note: You have access to a tool, in case you need it.
Only look up prices for the user's latest question. Do not repeat earlier lookups.
"""

# Creating a callback function for gradio
def chat(history):
    history = [{'role': h['role'], 'content': h['content']} for h in history]
    messages = [{'role': 'system', 'content': system_prompt}] + history

    cities = []
    image = None

    try:
        response = anthropic.chat.completions.create(
            model = MODEL,
            messages = messages, 
            tools = tool
        )

        while response.choices[0].finish_reason == "tool_calls":
            message = response.choices[0].message
            responses, new_cities = handle_tool_calls_and_return_cities(message)
            messages.append(message)
            messages.extend(responses)
            cities.extend(new_cities)

            response = anthropic.chat.completions.create(model= MODEL, messages= messages, tools= tool)
    
        reply = response.choices[0].message.content
    except Exception as e:
        print(f"Claude failed: {e}")
        reply = "Sorry, I can't answer right now. Please try again in a few minutes."
        cities = []


    history += [{"role":"assistant", "content":reply}]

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
