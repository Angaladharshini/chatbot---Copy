# -*- coding: utf-8 -*-
"""
Created on Fri May  1 18:49:17 2026

@author: Dharshini
"""

print("🤖 Chatbot ready! Type 'exit' to stop.\n")

while True:
    user = input("You: ").lower()

    if user == "exit":
        print("Bot: Bye 👋")
        break

    # Mood detection (keyword-based)
    if "happy" in user or "good" in user:
        print("Bot: Super! Keep going 💪 Study well!")
    
    elif "sad" in user or "bad" in user or "depressed" in user:
        print("Bot: Konjam relax pannu 🙂 everything will be ok")
    
    elif "tired" in user or "stress" in user or "pressure" in user:
        print("Bot: Take small break + try 25 mins study (Pomodoro)")
    
    elif "exam" in user:
        print("Bot: Don't worry! Plan panni padicha easy ah clear pannalaam 📚")
    
    else:
        print("Bot: Sorry, I am still learning 🙂")
        