import pyttsx3
import speech_recognition as sr
engine = pyttsx3.init()
recognizer = sr.Recognizer()
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()
    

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