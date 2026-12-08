
# TASK 4: BASIC CHATBOT

# Function to create chatbot
def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Type 'bye' to exit the chatbot.")

    # Loop to interact with user
    while True:

        user = input("\nYou: ").lower().strip()

        # Predefined replies
        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

# Calling the function
chatbot()
