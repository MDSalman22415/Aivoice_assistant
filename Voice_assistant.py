import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes 
import os

def listen_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print("You said:", data)
            return data.lower()
        except sr.UnknownValueError:
            print("Did not understand")
            return ""

def speak_text(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 150)
    engine.say(x)
    engine.runAndWait()

if __name__ == '__main__':
    speak_text("I am Rambo. To start your assistant say Rambo wake up")

    # Wake up loop
    while True:
        wake = listen_speech()
        if "rambo wake up" in wake:   # fixed lowercase matching
            speak_text("I am ready sir")
            break

    # Main command loop
    while True:
        activation = listen_speech()

        if activation == "":
            continue

        if "your name" in activation:
            speak_text("My name is Rambo") 

        elif "owner name" in activation:
            speak_text("My owner name is Salman")

        elif "open whatsapp" in activation:
            speak_text("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com/")

        elif "open chat g p t" in activation or "open chatgpt" in activation:
            speak_text("Opening ChatGPT")
            webbrowser.open("https://chat.openai.com/")

        elif "open google" in activation:
            speak_text("Opening Google")
            webbrowser.open("https://www.google.com/")

        elif "open gmail" in activation:
            speak_text("Opening Gmail")
            webbrowser.open("https://mail.google.com/")

        elif "open facebook" in activation:
            speak_text("Opening Facebook")
            webbrowser.open("https://www.facebook.com/")

        elif "open instagram" in activation:
            speak_text("Opening Instagram")
            webbrowser.open("https://www.instagram.com/")

        elif "open twitter" in activation:
            speak_text("Opening Twitter")
            webbrowser.open("https://twitter.com/")

        elif "open linkedin" in activation:
            speak_text("Opening LinkedIn")
            webbrowser.open("https://www.linkedin.com/")

        elif "open amazon" in activation:
            speak_text("Opening Amazon")
            webbrowser.open("https://www.amazon.in/")

        elif "open flipkart" in activation:
            speak_text("Opening Flipkart")
            webbrowser.open("https://www.flipkart.com/")

        elif "open netflix" in activation:
            speak_text("Opening Netflix")
            webbrowser.open("https://www.netflix.com/")

        elif "open hotstar" in activation:
            speak_text("Opening Hotstar")
            webbrowser.open("https://www.hotstar.com/")

        elif "open spotify" in activation:
            speak_text("Opening Spotify")
            webbrowser.open("https://open.spotify.com/")

        elif "open github" in activation:
            speak_text("Opening GitHub")
            webbrowser.open("https://github.com/")

        elif "open stack overflow" in activation:
            speak_text("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com/")

        elif "open telegram" in activation:
            speak_text("Opening Telegram")
            webbrowser.open("https://web.telegram.org/")

        elif "open canva" in activation:
            speak_text("Opening Canva")
            webbrowser.open("https://www.canva.com/")

        elif "open wikipedia" in activation:
            speak_text("Opening Wikipedia")
            webbrowser.open("https://www.wikipedia.org/")
        elif"play song" in activation:
            speak_text("Opening song")
            webbrowser.open("https://www.youtube.com/watch?v=rNpaYXAO2K4&list=RDrNpaYXAO2K4&start_radio=1")
        elif"who is aale giralfriend" in activation:
            speak_text("Poja")
        elif "program exit" in activation:
            speak_text("Thanks for using this assistant")
            break  
        else:
            speak_text("Command not recognized")
