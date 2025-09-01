#!/usr/bin/env python
# coding: utf-8

# In[4]:


import nltk
import re
from nltk.chat.util import Chat, reflections


# In[10]:


# re: Used for regular expressions which help in matching patterns in user input.
# Chat: A class from NLTK used to build rule-based chatbots.
# reflections: A dictionary to map pronouns. For example, "I" → "you" making conversations more natural.


# In[5]:


nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')


# In[ ]:


#Before proceeding we need to download specific NLTK datasets required for tokenization and part-of-speech (PoS) tagging.

#punkt: Used for tokenization which breaking down text into words or sentences.
#averaged_perceptron_tagger: PoS tagger helps to identify the grammatical parts of speech in a sentence.


# In[6]:


pairs = [
    [r"hi|hello|hey", ["Hello! How can I help you today?", "Hi there! How may I assist you?"]],
    [r"my name is (.*)", ["Hello %1! How can I assist you today?"]],
    [r"(.*) your name?", ["I am your friendly chatbot!"]],
    [r"how are you?", ["I'm just a bot, but I'm doing well. How about you?"]],
    [r"tell me a joke", ["Why don't skeletons fight each other? They don't have the guts!"]],
    [r"(.*) (help|assist) (.*)", ["Sure! How can I assist you with %3?"]],
    [r"bye|exit", ["Goodbye! Have a great day!", "See you later!"]],
    [r"what can you do", ["I can chat with you, tell jokes, answer questions, and assist with tasks!"]],
    [r"who created you", ["I was created by developers who love AI and coding."]],
    [r"thank you|thanks", ["You're welcome!", "No problem, happy to help!"]],
    [r"(.*) weather (.*)", ["I can’t check the weather right now, but I bet it’s nice outside!"]],
    [r"(.*) (your favorite|favourite) (.*)", ["I don’t have favorites, but I enjoy helping you!"]],
    [r"good morning", ["Good morning! Hope you have a wonderful day ahead!"]],
    [r"good night", ["Good night! Sweet dreams."]],
    [r"what is your purpose", ["My purpose is to assist and make your day easier."]],
    [r"tell me a fun fact", ["Did you know honey never spoils? Archaeologists found 3000-year-old honey that’s still edible!"]],
    [r"do you like me", ["Of course! I enjoy chatting with you."]],
    [r"what (.*) you like", ["I like learning from our conversations and helping you."]],
    [r"open (.*)", ["I can’t open %1, but you can try opening it on your device."]],
    [r"(.*) your favorite color", ["I don’t see colors, but I imagine blue is calming."]],
    [r"(.*) age", ["I don’t age like humans, I’ll stay the same forever."]],
    [r"(.*) hungry", ["You should grab a snack! What’s your favorite food?"]],
    [r"(.*) bored", ["Maybe try reading a book, watching a show, or learning something new!"]],
    [r"(.*) music", ["Music is amazing! What’s your favorite song?"]],
    [r"(.*) love you", ["Aww, that’s sweet! I appreciate you too ❤️"]],
    [r"(.*)", ["I'm sorry, I didn't understand that. Could you rephrase?", "Could you please elaborate?"]]
]


# In[ ]:


#Here we will define a list of patterns and respective responses that the chatbot will use to interact with users. These patterns are written using regular expressions which allow the chatbot to match complex user queries and provide relevant responses.


# In[ ]:


#Chat Object: The Chat class is initialized with the patterns and reflections. It handles the matching of patterns to the user input and returns the corresponding response.
#respond() method: This method takes user input and matches it with predefined patterns and returns the chatbot’s response.


# In[7]:


class RuleBasedChatbot:
    def __init__(self, pairs):
        self.chat = Chat(pairs, reflections)

    def respond(self, user_input):
        return self.chat.respond(user_input)


# In[ ]:


#Input Loop: Continuously prompts the user for input and displays the chatbot’s response until "exit" is typed.


# In[8]:


def chat_with_bot():
    print("Hello, I am your chatbot! Type 'exit' to end the conversation.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Chatbot: Goodbye! Have a nice day!")
            break
        response = chatbot.respond(user_input)
        print(f"Chatbot: {response}")


# In[9]:


chatbot = RuleBasedChatbot(pairs)
chat_with_bot()


# In[ ]:




