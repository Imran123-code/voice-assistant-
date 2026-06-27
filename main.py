from Speech import speak, listen
import pyautogui
import pygetwindow as gw
import datetime
import time
import os
import webbrowser
import urllib.parse

speak("how can i help you sir.")
while True:
    text = listen()
    if not text:
        continue
    if "hello" in text:
        speak("Hello how are you")
    elif "assalam walekum" in text:
        speak("walikum asalam")

    elif "good morning" in text:
        speak("Good Morning")

    elif "how are you" in text:
        speak("I am fine")

    elif "exit" in text:
        speak("Good bye sir")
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
    # adding music controls 
    elif "open youtube" in text:
        speak("What should I search for?")

        query = listen()

        if not query:
            continue

        speak(f"Searching for {query}")

        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
        webbrowser.open(url)
    elif "play music" in text:
        speak("Playing music")
        pyautogui.press("playpause")
    elif "pause music" in text:
        speak("Pausing music")
        pyautogui.press("playpause")
    elif "next song" in text:
        speak("Playing next song")
        pyautogui.press("nexttrack")

    elif "previous song" in text:
        speak("Playing previous song")
        pyautogui.press("prevtrack")

    elif "volume up" in text:
        speak("Increasing volume")
        pyautogui.press("volumeup")

    elif "volume down" in text:
        speak("Decreasing volume")
        pyautogui.press("volumedown")

    elif "mute" in text:
        speak("Muting volume")
        pyautogui.press("volumemute")
    #writing funtionality 
    elif "write" in text:
        speak("What should I write?")

        query = listen()

        if not query:
            continue

        print(repr(query))

        speak("Writing now")

        # os.system("notepad")
        os.startfile("notepad.exe")

        time.sleep(2)

        notepad = gw.getWindowsWithTitle("Untitled - Notepad")[0]

        notepad.activate()

        time.sleep(1)

        pyautogui.write(query, interval=0.05)
    # adding some file functionality 
    elif "save file" in text:
        speak("Saving file")
        pyautogui.hotkey("ctrl", "s")
    elif "copy" in text:
        speak("Copying")
        pyautogui.hotkey("ctrl", "c")
    elif "paste" in text:
        speak("Pasting")
        pyautogui.hotkey("ctrl", "v")
    elif "cut" in text:
        speak("Cutting")
        pyautogui.hotkey("ctrl", "x")
    elif "undo" in text:
        speak("Undo")
        pyautogui.hotkey("ctrl", "z")
    elif "redo" in text:
        speak("Redo")
        pyautogui.hotkey("ctrl", "y")
    elif "select all" in text:
        speak("Selecting all")
        pyautogui.hotkey("ctrl", "a")
    elif "new file" in text:
        speak("Creating new file")
        pyautogui.hotkey("ctrl", "n")
    elif "press" in text:
        speak("Pressing Enter")
        pyautogui.press("enter")
    # window controls
    elif "close window" in text:
        speak("Closing window")
        pyautogui.hotkey("alt", "f4")
    elif "minimize window" in text:
        speak("Minimizing window")
        pyautogui.hotkey("win", "down")
    elif "maximise window" in text:
        speak("Maximizing window")
        pyautogui.hotkey("win", "up")
    elif "switch window" in text:
        speak("Switching window")
        pyautogui.hotkey("alt", "tab")
    elif "show desktop" in text:
        speak("Showing desktop")
        pyautogui.hotkey("win", "d")
    elif "task view" in text:
        speak("Opening task view")
        pyautogui.hotkey("win", "tab")
    else:

        speak("Sorry, I didn't catch that. Could you repeat?")
    
