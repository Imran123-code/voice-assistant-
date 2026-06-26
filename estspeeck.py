import pyttsx3

engine = pyttsx3.init()

while True:
    text = input("Enter: ")

    if text == "exit":
        break

    engine.say(text)
    engine.runAndWait()