import os
from dotenv import load_dotenv
from openai import OpenAI


MODEL = "claude-sonnet-5-6"


# Loading API key..
load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')

openai = OpenAI()

anthropic_url = "https://api.anthropic.com/v1/"

anthropic = OpenAI(base_url= anthropic_url, api_key= anthropic_api_key)
