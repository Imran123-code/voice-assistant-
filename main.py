import pyttsx3
import speech_recognition as sr
import datetime
import os
import webbrowser
import urllib.parse

# engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init("sapi5")
    # recognizer = sr.Recognizer()
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    text = recognizer.recognize_google(audio)
    text = text.lower()
    print(text)

    if "Cryon hello" in text:
        speak("Hello how are you")
    elif "v assalam walekum" in text:
        speak("walikum asalam")

    elif "Cryon good morning" in text:
        speak("Good Morning")

    elif "Cryonhow are you" in text:
        speak("I am fine")

    elif "Cryon exit" in text:
        speak("Good bye Imran")
        break
    elif "what is your name" in text:
        speak("My name is Cryon.")
    elif "Cryon who made you" in text:
        speak("Imran created me.")
    elif "thank you" in text:
        speak("You're welcome.")
    elif "Cryon bye" in text:
        speak("Goodbye. Have a nice day.")
        break
    elif "Cryon time" in text:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
    elif "Cryon date" in text:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")
    elif "Cryon open notepad" in text:
        speak("Opening Notepad")
        os.system("notepad")
    elif "Cryon open calculator" in text:
        speak("Opening Calculator")
        os.system("calc")

    elif "Cryon open paint" in text:
        speak("Opening Paint")
        os.system("mspaint")
    elif "Cryon open command prompt" in text:
        speak("Opening Command Prompt")
        os.system("start cmd")
    elif "Cryon open file explorer" in text:
        speak("opening explorer")
        os.system("explorer")
    elif "Cryon open task manager" in text:
        speak("opening task manager ")
        os.system("taskmgr")
    elif "Cryon open chrome" in text:
        speak("Opening Chrome")
        os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    elif "Cryon search" in text:
        speak("What should I search for?")
        
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)

        query = recognizer.recognize_google(audio)
        print(query)

        speak(f"Searching for {query}")

        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
        webbrowser.open(url)
    elif "Cryon open python website" in text:
        speak("opning python website")
        webbrowser.open("https://www.python.org/")
    elif "Cryon open youtube and search" in text:
        speak("What should I search for?")
        
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)

        query = recognizer.recognize_google(audio)
        print(query)

        speak(f"Searching for {query}")

        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
        # webbrowser.open(url)
        os.startfile(r"C:\Path\To\YouTube.exe")
    elif "Cryon open github" in text:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")
    elif "Cryon open chat g p t" in text:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")
    elif "Cryon open linkedin" in text:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
    elif "Cryon open facebook" in text:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "Cryon open instagram" in text:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    else:
        speak("Sorry, I didn't understand.")
    