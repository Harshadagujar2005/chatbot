import re
import random

def chatbot():
    print("🤖 Chatbot: Hello! I am your updated chatbot with memory.")
    print("Type 'exit' anytime to end the chat.\n")

    user_name = None  # memory to store the name

    while True:
        user_input = input("You: ").lower().strip()

        # Exit condition
        if re.search(r"\b(exit|quit|bye)\b", user_input):
            print("🤖 Chatbot: Goodbye! Have a wonderful day 👋")
            break

        # Greeting
        elif re.search(r"\b(hi|hello|hey|good morning|good evening)\b", user_input):
            responses = [
                "Hello! How can I help you today?",
                "Hey there! 😊",
                "Hi! What’s up?"
            ]
            print("🤖 Chatbot:", random.choice(responses))

        # Asking bot's well-being
        elif re.search(r"how.*you", user_input):
            print("🤖 Chatbot: I'm just a chatbot, but I’m doing great! Thanks for asking 💫")

        # Asking bot's name
        elif re.search(r"(your name|who are you)", user_input):
            print("🤖 Chatbot: My name is RuleBot 3.0 🤖. Nice to meet you!")

        # Detecting when user introduces their name
        elif re.search(r"my name is (.+)", user_input):
            user_name = re.search(r"my name is (.+)", user_input).group(1).strip().title()
            print(f"🤖 Chatbot: Nice to meet you, {user_name}! 🌟")

        # User asks their stored name
        elif re.search(r"what.?my name", user_input):
            if user_name:
                print(f"🤖 Chatbot: Of course! Your name is {user_name} 😃")
            else:
                print("🤖 Chatbot: I don’t know your name yet. Tell me by saying 'my name is ...'")

        # Asking about time
        elif re.search(r"time", user_input):
            print("🤖 Chatbot: I don’t have a clock yet, but I bet it’s a good time to smile 😄")

        # Saying thanks
        elif re.search(r"thank", user_input):
            print("🤖 Chatbot: You’re most welcome! 🙌")

        # Asking about weather
        elif re.search(r"weather", user_input):
            print("🤖 Chatbot: I can’t check the weather yet, but I hope it’s sunny 🌞")

        # Default fallback
        else:
            fallback_responses = [
                "Sorry, I don’t understand that. Can you rephrase?",
                "Hmm 🤔 I’m not sure about that.",
                "Interesting! Tell me more..."
            ]
            print("🤖 Chatbot:", random.choice(fallback_responses))

# Run chatbot
chatbot()
