
#Basic ruled chatbot
def chatbot():
    print("Hello welcome to chatbot!How can i Help you!")
    while True:
        user =input("Ask Any Thing!").lower()
        if user =="hello":
            print("Hi!")
        elif user == "how are you":
            print("I am fine,Thank you!")
        elif user =="bye":
            print("Okay!Good bye!")
            break
        else:
            print("I cant help with that !")
chatbot()
