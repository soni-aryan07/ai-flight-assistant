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

    response = anthropic.chat.completions.create(
        model = MODEL,
        messages = messages, 
        tools = tool
    )

    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        responses, cities = handle_tool_calls_and_return_cities(message)
        messages.append(message)
        messages.extend(responses)

        response = anthropic.chat.completions.create(model= MODEL, messages= messages, tools= tool)
    
    reply = response.choices[0].message.content
    history += [{"role":"assistant", "content":reply}]

    voice = talker(reply)

    if cities:
        image = artist(cities[0])
    
    return history, voice, image
