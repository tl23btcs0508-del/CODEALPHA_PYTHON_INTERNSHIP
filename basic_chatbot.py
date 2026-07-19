# CodeAlpha Internship - Task 4
# Basic Chatbot

def chatbot():
    print("=" * 45)
    print("      WELCOME TO BASIC CHATBOT")
    print("=" * 45)
    print("Type 'bye' to end the conversation.\n")

    while True:
        user = input("You: ").strip().lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user == "hi":
            print("Bot: Hello! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thank you! How are you?")

        elif user == "your name":
            print("Bot: My name is CodeAlpha Chatbot.")

        elif user == "what can you do":
            print("Bot: I can answer simple questions and have a basic conversation.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day!")
            break

        else:
            print("Bot: Sorry, I don't understand that. Please try another question.")

# Run the chatbot
chatbot()
