print("=================================")
print("      RULE-BASED AI CHATBOT")
print("=================================")
print("Type 'help' to see all commands.")
print("Type 'bye' to exit.")

while True:

    user_input = input("\nYou: ").lower()

    # Greetings
    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello! Nice to meet you.")

    # Introduction
    elif user_input == "who are you":
        print("Bot: I am a rule-based AI chatbot.")

    # Name
    elif user_input == "what is your name":
        print("Bot: My name is ChatBot.")

    # Health
    elif user_input == "how are you":
        print("Bot: I am doing great. Thanks for asking!")

    # Creator
    elif user_input == "who created you":
        print("Bot: I was created by a Python programmer.")

    # Python
    elif user_input == "python":
        print("Bot: Python is a popular programming language.")

    # Best Programming Language
    elif user_input == "best programming language":
        print("Bot: Python and Java are excellent languages for placements.")

    # Motivation
    elif user_input == "motivate me":
        print("Bot: Success comes from consistent practice. Keep coding every day!")

    # Joke
    elif user_input == "tell me a joke":
        print("Bot: Why did the programmer quit his job? Because he didn't get arrays!")

    # Thank You
    elif user_input == "thank you":
        print("Bot: You're welcome!")

    # Square Calculator
    elif user_input.startswith("square "):
        try:
            num = int(user_input.split()[1])
            print(f"Bot: Square of {num} is {num * num}")
        except:
            print("Bot: Please enter a valid number.")

    # Help Menu
    elif user_input == "help":
        print("\nAvailable Commands:")
        print("hi")
        print("hello")
        print("who are you")
        print("what is your name")
        print("how are you")
        print("who created you")
        print("python")
        print("best programming language")
        print("motivate me")
        print("tell me a joke")
        print("thank you")
        print("square <number>")
        print("bye")

    # Exit
    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    # Unknown Input
    else:
        print("Bot: Sorry, I don't understand that command.")
        print("Bot: Type 'help' to see available commands.")