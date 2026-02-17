import nltk
import time
from nltk.chat.util import Chat, reflections

nltk.download('punkt')

pairs = [
    [r"hi|hello|hey",
     ["Hello! How can I help you?",
      "Hi there! What can I do for you?"]],

    [r"my name is (.*)",
     ["Nice to meet you, %1!"]],

    [r"(.*) your name\??",
     ["I am a rule-based chatbot built using Python."]],

    [r"how are you",
     ["I'm doing good! How can I assist you?"]],

    [r"(help|assist)",
     ["Sure, I am here to help you."]],

    [r"tell me a joke",
     ["Why do programmers love Python? Because it’s easy to understand!"]],

    [r"thank you|thanks",
     ["You're welcome!", "Happy to help!"]],

    [r"(.*)",
     ["Sorry, I didn't understand that. Please try again."]]
]

class Chatbot:
    def __init__(self, pairs):
        self.chat = Chat(pairs, reflections)

    def respond(self, user_input):
        return self.chat.respond(user_input)

def start_chat():
    print("Welcome to the Rule-Based Chatbot")
    print("Type 'bye', 'exit' or 'quit' to end the chat\n")

    bot = Chatbot(pairs)

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a nice day.")
            break

        reply = bot.respond(user_input)
        time.sleep(0.5)
        print("Chatbot:", reply)

start_chat()
