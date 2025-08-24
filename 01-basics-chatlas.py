from chatlas import ChatGoogle
from dotenv import load_dotenv

load_dotenv()  # Loads GOOGLE_API_KEY from the .env file

chat = ChatGoogle(system_prompt="You are a terse assistant.")

# Explore the chat object
chat

chat.chat("What is the capital of the moon?")

chat.chat("Are you sure?")
