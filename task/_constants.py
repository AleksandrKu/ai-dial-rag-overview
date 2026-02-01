import os
import dotenv
dotenv.load_dotenv()

DIAL_URL = 'https://ai-proxy.lab.epam.com'
API_KEY = os.getenv('DIAL_API_KEY', '')
MODEL_NAME = os.getenv('MODEL_NAME', 'gpt-4o')