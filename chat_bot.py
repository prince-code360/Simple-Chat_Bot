
# ---------------------------------------------------Using Python Dictionary make a simple chatbot--------------------------------------------------------------------------
responses = {
    "hi": "Hello!",
    "hello": "Hi there!",
    "how are you": "I'm just a bot, i am always fine!",
    "what is your name": "I am a simple chatbot .My creater not give a name...",
    "bye": "Goodbye!",
    "help": "how can i help you",
    "exit": "exit"  # special command to exit
}

print("Chatbot: Hello! Can I Help You--  (Type 'exit' to quit)")

while True:
    user_input = input("You: ").lower()

    # Check if the input is in the dictionary
    if user_input in responses:
        if responses[user_input] == "exit":
            print(" Chatbot: Bye! Have a nice day!")
            break
        else:
            print("Chatbot:", responses[user_input])
    else:
        print("Chatbot: Sorry, I am not able to give answer because I am a simple and basic chatbot.")
        print("PLEASE SEARCH ON ANY POPULAR SEARCH ENGINE.")

