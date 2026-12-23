print("Welcom to my chatbot!")
print("You can talk to me.")
print("Type 'Bye' to exit the chat.")

while True:
    user = input("You : ").lower()

    if user == "hello":
        print("Bot : Hello! How can I help you?")

    elif user == "what can you do ?":
        print("Bot : I can answer your basic questions.")

    elif user == "thank you":
        print("Bot : You're welcome!")
    
    elif user == "what is python ?":
        print("Bot: Python is a programming language.")
    
    elif user == "what is your name ?":
        print("Bot: My name is Python Chatbot!")
    
    elif user == "who created you ?":
        print("Bot: I was created using Python.")
    
    elif user == "what is your purpose ?":
        print("Bot: I am here to answer basic questions.")
    
    elif user == "what is programming ?":
        print("Bot: Programming means giving instructions to a computer.")
    
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")