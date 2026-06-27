import pygetwindow as gw
import pyautogui
import os
import time

os.startfile("notepad.exe")

time.sleep(2)

notepad = gw.getWindowsWithTitle("Untitled - Notepad")[0]

notepad.activate()

time.sleep(1)

pyautogui.write("Hello Imran", interval=0.05)