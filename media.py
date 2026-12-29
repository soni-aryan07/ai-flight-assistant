import base64
from io import BytesIO
from PIL import Image
from config import openai

# save the image
image_cache = {}

# Generating image
def artist(city):
    key = city.lower()

    if key in image_cache: 
        return image_cache[key]    #Checking if the image already exists and then exit the function without any new API call

    print(f"Generating new image for {city}")

    image_response = openai.images.generate(
        model = "gpt-image-2",
        prompt = f"A vibrant pop-art travel poster of {city}, showing its famous landmarks, architecture and food. No people, no characters, no brand names or logos.",
        size = "1024x1024"
    )

    image_base64 = image_response.data[0].b64_json
    image_data = base64.b64decode(image_base64)
    result = Image.open(BytesIO(image_data))

    image_cache[key] = result

    return result

# Generating text-to-speech audio
def talker(message):
    response = openai.audio.speech.create(
        model= 'gpt-4o-mini-tts',
        voice= 'coral',
        input=message
    )

    return response.content
