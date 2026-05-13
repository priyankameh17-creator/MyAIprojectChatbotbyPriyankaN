import random

responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "hours": ["We are open from 9 AM to 6 PM Monday to Saturday."],
    "order": ["Please provide your order ID to track your order."],
    "return": ["You can return products within 7 days of delivery."],
    "payment": ["We accept UPI, Credit Card, Debit Card, and Net Banking."],
    "bye": ["Goodbye!", "Have a great day!", "See you soon!"]
}


def chatbot():
    print("Customer Service Bot: Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        found = False

        for key in responses:
            if key in user_input:
                print("Bot:", random.choice(responses[key]))
                found = True
                break

        if user_input == "bye":
            print("Bot:", random.choice(responses["bye"]))
            break

        if not found:
            print("Bot: Sorry, I didn't understand that.")


chatbot()
