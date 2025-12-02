#projectttt
import matplotlib
import pyttsx3
import speech_recognition as sr
import webbrowser
import os

mic= sr.Recognizer()
with sr.Microphone() as source:
    print("start speaking ....")
    voice = mic.listen(source)
    text=mic.recognize_google(voice)
    
if "open notepad" in text:
    print("opening notepad")
    os.system("notepad")

