import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(auth_token=os.getenv("ANTHROPIC_API_KEY"))

def ask_claude(question):
    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=1024,
        messages=[{"role": "user", "content": question}]
    )
    return response.content[0].text

if __name__ == "__main__":
    print("Ask Claude anything (type 'quit' to exit):")
    while True:
        question = input("\nYou: ")
        if question.lower() == "quit":
            break
        answer = ask_claude(question)
        print(f"\nClaude: {answer}")