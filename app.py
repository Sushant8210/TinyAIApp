import openai
from dotenv import load_dotenv
import os


# Load API key from .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def ask_question(question):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",  # latest model
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message['content'].strip()

print("Welcome to AI Q&A Bot! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    answer = ask_question(user_input)
    print("AI:", answer)
