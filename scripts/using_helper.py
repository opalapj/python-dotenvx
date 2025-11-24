import os

from dotenv import load_dotenv


load_dotenv()
print(f"Welcome to {os.getenv('LANGUAGE')}!")
