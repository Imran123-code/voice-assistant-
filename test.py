# import pyttsx3

# engine = pyttsx3.init()

# engine.say("Hello Imran")
# engine.runAndWait()

# elif "open youtube and search" in text:
#         speak("What should I search for?")
        
#         with sr.Microphone() as source:
#             print("Listening...")
#             audio = recognizer.listen(source)

#         query = recognizer.recognize_google(audio)
#         print(query)

#         speak(f"Searching for {query}")

#         url = "https://www.youtube.com/search?q=" + urllib.parse.quote(query)
#         webbrowser.open(url)

# ==========================================================================================================

import pyttsx3
import speech_recognition as sr
import datetime
import os
import webbrowser
import urllib.parse

# engine = pyttsx3.init("sapi5")
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    # engine = pyttsx3.init("sapi5")
    # recognizer = sr.Recognizer()
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()
    # engine.stop()
    print("Speak function called")
    

def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )
            # recognizer.adjust_for_ambient_noise(source, duration=1)
            text = recognizer.recognize_google(audio)
            text = text.lower()
            print(text)
            return text
        except sr.UnknownValueError:
            print("Sorry, I didn't understand.")
            return ""

        except sr.RequestError:
            print("No internet connection.")
            return ""

        except sr.WaitTimeoutError:
            print("Listening timed out.")
            return ""

        except Exception as e:
            print("Error:", e)
            return ""
    
while True:
    text = listen()
    if "hello" in text:
        speak("Hello how are you")
    elif "assalam walekum" in text:
        speak("walikum asalam")

    elif "good morning" in text:
        speak("Good Morning")

    elif "how are you" in text:
        speak("I am fine")

    elif "exit" in text:
        speak("Good bye Imran")
        break
    elif "what is your name" in text:
        speak("My name is jarvis.")
    elif "who made you" in text:
        speak("Imran created me.")
    elif "thank you" in text:
        speak("You're welcome.")
    elif "bye" in text:
        speak("Goodbye. Have a nice day.")
        break
    elif "time" in text:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
    elif "date" in text:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")
    elif "open notepad" in text:
        speak("Opening Notepad")
        os.system("notepad")
    elif "open calculator" in text:
        speak("Opening Calculator")
        os.system("calc")

    elif "open paint" in text:
        speak("Opening Paint")
        os.system("mspaint")
    elif "open command prompt" in text:
        speak("Opening Command Prompt")
        os.system("start cmd")
    elif "open file explorer" in text:
        speak("opening explorer")
        os.system("explorer")
    elif "open task manager" in text:
        speak("opening task manager ")
        os.system("taskmgr")
    elif "open chrome" in text:
        speak("Opening Chrome")
        os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    elif "search" in text:
        speak("What should I search for?")
        
        text = listen()
        if not text:
    continue
        speak(f"Searching for {text}")

        url = "https://www.google.com/search?q=" + urllib.parse.quote(text)
        webbrowser.open(url)
    elif "open python website" in text:
        
        speak("opning python website")
        webbrowser.open("https://www.python.org/")
    elif "open youtube and search" in text:
        speak("What should I search for?")
        
        text = listen()
        speak(f"Searching for {text}")

        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(text)
        # webbrowser.open(url)
        os.startfile(r"C:\Path\To\YouTube.exe")
    elif "open github" in text:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")
    elif "open chat g p t" in text:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")
    elif "open linkedin" in text:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
    elif "open facebook" in text:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in text:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    else:
        speak("Sorry, I didn't understand.")
    