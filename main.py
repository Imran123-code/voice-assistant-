import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

engine.say("Hello Imran")

engine.runAndWait()