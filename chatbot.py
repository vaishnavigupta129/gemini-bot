import os
from google import genai
from dotenv import load_dotenv

# 1. Load the variables from the .env file
load_dotenv()

# 2. Access the key securely
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API Key not found! Check your .env file.")

# 3. Configure Gemini
client = genai.Client(api_key=api_key)

# Use a valid model ID
model_id = "gemini-2.5-flash" 

# 4. Start chat session using client.chats.create
chat = client.chats.create(model=model_id)

def get_gemini_response(user_input):
    # Use the chat object to send messages
    response = chat.send_message(user_input)
    return response.text

# Test your secure assistant with a loop
if __name__ == "__main__":
    print("AI Assistant initialized. Type 'exit' to stop.")
    while True:
        user_query = input("\nAsk me anything: ")
        if user_query.lower() == 'exit':
            break
        
        try:
            print("AI:", get_gemini_response(user_query))
        except Exception as e:
            print(f"An error occurred: {e}")