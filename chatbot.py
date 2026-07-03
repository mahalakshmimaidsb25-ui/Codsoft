print("===================================")
print("       CHATBOT")
print("===================================")
print("Hello! I am your virtual assistant.")
print("Let's have a conversation.\n")

while True:
    user = input("You: ").lower()
    if user == "hi" or user == "hello" or user == "hey":
        print("Bot: Hello! Nice to meet you.")
    elif user == "how are you":
        print("Bot: I am doing great. Thank you!")
    elif user == "what is your name":
        print("Bot: My name is ChatBot.")
    elif user == "who created you":
        print("Bot: I was created using Python.")
    elif user == "good morning":
        print("Bot: Good Morning!")
    elif user == "good afternoon":
        print("Bot: Good Afternoon!")
    elif user == "good evening":
        print("Bot: Good Evening!")
    elif user == "good night":
        print("Bot: Good Night!")
    elif user == "thank you":
        print("Bot: You are welcome!")
    elif user == "thanks":
        print("Bot: Happy to help!")
    elif user == "how old are you":
        print("Bot: I don't have an age like humans.")
    elif user == "where are you from":
        print("Bot: I live inside a Python program.")
    elif user == "are you a robot":
        print("Bot: Yes, I am a chatbot.")
    elif user == "what is python":
        print("Bot: Python is a simple and powerful programming language.")
    elif user == "what is java":
        print("Bot: Java is an object-oriented programming language.")
    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")
    elif user == "what is machine learning":
        print("Bot: Machine Learning helps computers learn from data.")
    elif user == "what is your favorite color":
        print("Bot: I like every color!")
    elif user == "what is your favorite food":
        print("Bot: I don't eat food, but pizza sounds delicious.")
    elif user == "tell me a joke":
        print("Bot: Why did the computer sneeze? It caught a virus!")
    elif user == "tell me a fact":
        print("Bot: The first computer bug was an actual insect found in a computer.")
    elif user == "what is 2 + 2":
        print("Bot: The answer is 4.")
    elif user == "what is the capital of india":
        print("Bot: New Delhi is the capital of India.")
    elif user == "what is the capital of tamil nadu":
        print("Bot: Chennai is the capital of Tamil Nadu.")
    elif user == "what day is today":
        print("Bot: Sorry, I cannot check today's date.")
    elif user == "can you help me":
        print("Bot: Of course! Ask me a simple question.")
    elif user == "help":
        print("Bot: You can ask about Python, Java, AI, capitals, greetings, or jokes.")
    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")
    elif user == "i am bored":
        print("Bot: Try learning Python or solving coding problems!")
    elif user == "i love coding":
        print("Bot: That's great! Keep practicing every day.")
    elif user == "bye" or user == "exit":
        print("Bot: Thank you for chatting with me!")
        print("Bot: Goodbye! Have a nice day.")
        break;
    else:
        print("Bot: Sorry, I don't understand that. Please ask another question.")
