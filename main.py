import pyttsx3
import speech_recognition as sr
import datetime

# engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()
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

    if "hello" in text:
        speak("Hello how are you")

    elif "good morning" in text:
        speak("Good Morning")

    elif "how are you" in text:
        speak("I am fine")

    elif "exit" in text:
        speak("Good bye Imran")
        break
    elif "what is your name" in text:
        speak("My name is Jarvis.")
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

    else:
        speak("Sorry, I didn't understand.")
    