# Basic Chatbot using if-elif, functions, and input/output

def chatbot():

    print("=== Simple Chatbot ===")
    print("Type 'bye' to stop the chat.\n")

    while True:

        user_input = input("You: ").strip().lower()

        # Ignore empty input
        if user_input == "":
            continue

        if user_input == "hello":
            print("Bot: Hi!")

        elif user_input == "how are you":
            print("Bot: I am fine, thanks!")

        

        elif user_input == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")


# Function call
chatbot()