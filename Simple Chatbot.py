# Simple Rule-Based Chatbot

print("===================================")
print("      Welcome to Simple Chatbot")
print("Type 'bye' to end the conversation.")
print("===================================")

while True:
    user = input("\nYou: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: My name is Python Chatbot.")

    elif user == "who created you":
        print("Bot: I was created using Python.")

    elif user == "what can you do":
        print("Bot: I can answer simple questions and chat with you.")

    elif user == "help":
        print("Bot: You can ask me about my name, creator, or say hello.")

    elif user == "thank you" or user == "thanks":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that. Please try another question.")