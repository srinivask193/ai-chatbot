from groq import Groq
from dotenv import load_dotenv
import os

# Initialize Groq client
load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Conversation history - AI memory!
conversation_history = []

# System prompt - AI personality
system_prompt = """You are a helpful AI assistant. 
You remember previous messages in conversation.
You give clear and concise answers.
You are friendly and professional."""

def chat(user_message):
    print(f"\nYou: {user_message}")
    
    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Send full history to AI
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt}
        ] + conversation_history
    )
    
    # Get AI response
    ai_response = response.choices[0].message.content
    
    # Add AI response to history
    conversation_history.append({
        "role": "assistant",
        "content": ai_response
    })
    
    print(f"AI: {ai_response}")
    return ai_response

def main():
    print("=" * 50)
    print("   AI Chatbot - Powered by Groq + Llama")
    print("=" * 50)
    print("Type 'quit' to exit")
    print("Type 'clear' to clear history")
    print("=" * 50)
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == "quit":
            print("Goodbye! 👋")
            break
            
        elif user_input.lower() == "clear":
            conversation_history.clear()
            print("History cleared! ✅")
            
        elif user_input == "":
            print("Please type something!")
            
        else:
            chat(user_input)

if __name__ == "__main__":
    main()