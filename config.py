import os
from dotenv import load_dotenv
from openai import OpenAI


MODEL = "claude-sonnet-5-6"


# Loading API key..
load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')

if openai_api_key:
    print(f"OpenAI API key found and begins with {openai_api_key[:5]}")
else:
    print('API key not found!')

if anthropic_api_key:
    print(f"Anthropic API key found and begins with {anthropic_api_key[:5]}")
else:
    print('Anthropic API key not found!')

openai = OpenAI()

anthropic_url = "https://api.anthropic.com/v1/"

anthropic = OpenAI(base_url= anthropic_url, api_key= anthropic_api_key)
