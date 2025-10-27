# # Simple rule-based chatbot
# def chatbot():
#     print("🤖 Welcome to Simple Chatbot!")
#     print("Type 'bye' to exit.\n")
    
#     while True:
#         user_input = input("You: ").lower()  # convert input to lowercase for consistency

#         if user_input in ["hello", "hi"]:
#             print("Bot: Hi!")
#         elif user_input in ["how are you", "how are you doing"]:
#             print("Bot: I'm fine, thanks!")
#         elif user_input in ["bye", "exit"]:
#             print("Bot: Goodbye!")
#             break
#         else:
#             print("Bot: Sorry, I don't understand that.")

# # Run the chatbot
# chatbot()




# Enhanced rule-based chatbot
def chatbot():
    print("🤖 Welcome to Simple Chatbot!")
    print("Type 'bye' to exit.\n")
    
    while True:
        user_input = input("You: ").lower().strip()  # remove extra spaces and lowercase

        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hi there! How are you?")
        elif user_input in ["how are you", "how are you doing"]:
            print("Bot: I'm fine, thanks for asking! How about you?")
        elif user_input in ["i am good", "i am fine", "doing well","fine","not bad"]:
            print("Bot: That's great to hear! 😄")
        elif user_input in ["what is your name", "who are you"]:
            print("Bot: I am a friendly chatbot created in Python. You can call me PyBot!")
        elif user_input in ["what do you do", "your purpose"]:
            print("Bot: I chat with you and make your day a little brighter! 🌟")
        elif user_input in ["bye", "exit", "see you"]:
            print("Bot: Goodbye! Have a great day 👋")
            break
        elif user_input in ["thank you", "thanks"]:
            print("Bot: You're welcome! 😊")
        elif user_input in ["how is the weather", "weather"]:
            print("Bot: I don't know the real weather yet, but I hope it's sunny and nice! ☀️")
        else:
            print("Bot: Sorry, I don't understand that. Can you try saying it differently?")

# Run the chatbot
chatbot()
