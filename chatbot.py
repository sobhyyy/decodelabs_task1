import random
print('Welcome to the chatbot! Type "exit" to end the conversation.')
responses = {
    ('hello', 'hi', 'hey'): [
        'Hello! How can I help you today?',
        'Hi there! What can I do for you?',
        'Hey! Nice to talk with you.',
        'Hello! Hope you are having a great day.',
        'Hi! How can I assist you?'
    ],

    ('how are you', 'how are you doing'): [
        'I am just a chatbot, but I am doing well! How about you?',
        'I am functioning perfectly today!',
        'Doing great! Thanks for asking.',
        'I am good. Ready to help you!',
        'Everything is running smoothly here.'
    ],

    ('what is your name', 'who are you'): [
        'I am a simple chatbot created to assist you with basic questions.',
        'You can call me Chatbot.',
        'I am your friendly AI chatbot assistant.',
        'I am a rule-based chatbot written in Python.',
        'I am here to chat and help with simple tasks.'
    ],

    ('what can you do', 'what are your capabilities'): [
        'I can respond to greetings and simple questions.',
        'I can have basic conversations with you.',
        'I can answer predefined questions.',
        'I can demonstrate simple AI chatbot logic.',
        'I can chat with you using rule-based responses.'
    ],

    ('thanks', 'thank you'): [
        'You are welcome!',
        'No problem!',
        'Glad I could help.',
        'Anytime!',
        'Happy to help!'
    ],

    ('bye', 'goodbye'): [
        'Goodbye! Have a great day!',
        'See you later!',
        'Bye! Take care.',
        'It was nice talking to you.',
        'Have a wonderful day!'
    ]
}
def chatbot_response(message):
    for keywords, reply in responses.items() :
        if message in keywords:
            return random.choice(reply)
    else:
        return 'I am sorry, I do not understand that.'


while True:
    user = input('You: ')
    if user.lower() == 'exit':
        print('Chatbot: Goodbye! Have a great day!')
        break
        
    response = chatbot_response(user.lower())
    print(f'Chatbot: {response}')
        

