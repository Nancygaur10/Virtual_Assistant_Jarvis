import speech_recognition as sr     # library for performing speech recognition (microphone, API's, engine) 
import requests                     
import pyttsx3
import os
import webbrowser
import pyaudio
# from gtts import gTTS
import pocketsphinx
import datetime

running = True
recognizer = sr.Recognizer()
engine = pyttsx3.init()

"""RATE"""
rate = engine.getProperty('rate')   # getting details of current speaking rate
engine.setProperty('rate', 150)     # setting up new voice rate

"""VOICE"""
voices = engine.getProperty('voices')       #getting details of current voice
engine.setProperty('voice', voices[0].id)   #changing index, changes voices. 0 for male

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet_user():
    hour = datetime.datetime.now().hour

    if 5<= hour <12:
        greeting = "Good Morning!"
    elif 12<= hour <17:
        greeting = "Good Afternoon!"
    elif 17<= hour <22:
        greeting = "Good Evening!"
    else:
        greeting = "Hello!"

    speak(f"{greeting},Nancy")

def calculate_expression(expression):
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return None

def process_command(command):
    global running
    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening Youtube.")
        return True

    elif "open chrome" in command:
        webbrowser.open("https://chrome.com")
        speak("Opening Chrome.")
        return True
    
    elif "open gmail" in command:
        webbrowser.open("https://gmail.com")
        speak("Opening Gmail.")
        return True
    
    elif "open calculator" in command:
        os.system('calc')
        speak("Opening Calculator.")
        return True
    
    elif "open notepad" in command:
        os.system('notepad')
        speak("Opening Notepad.")
        return True
    
    elif "your name" in command or "who are you" in command:
        speak("I am Jarvis. Nancy's Voice Assistant.")
    
    elif "calculate" in command:
        speak("Calculating Please Wait...")
        expression = command.replace("calculate","").strip()
        expression = expression.replace("plus","+").replace("minus","-").replace("times","*").replace("multiplied by","*").replace("divided by","/")
        expression = expression.strip()
        result = calculate_expression(expression)
        if result is not None:
            speak(f"The result is {result}")
        else:
            speak("Sorry, I could not calculate that.")
        return True

    elif "stop" in command or "exit" in command or "quit" in command:
        speak("Goodbye! Shutting Down Jarvis...")
        running = False
        return True

    else: 
        speak("Sorry, I did not understand the command")
        return False

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    greet_user()
    while running:
        # obtain audio from microphone
        r = sr.Recognizer()
        print("Recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=5, phrase_time_limit=5) 
            try:
                word = r.recognize_google(audio).strip().lower()
                print("Recognized word:", word)
            except sr.UnknownValueError:
                print("Could not understand audio")
                word = ""
            except sr.RequestError as e:
                print("Could not request results; {0}".format(e))
                word = ""

            if 'jarvis' in word:
                print("Jarvis Active....")
                speak("Yaa...")
                # Now listen for command
                with sr.Microphone() as source:
                    audio = r.listen(source, timeout=5, phrase_time_limit=2)
                    print("Listening for command")
                try:
                    command = r.recognize_google(audio).strip().lower()
                    print("Recognized command:", command)
                except sr.UnknownValueError:
                    print("Could not understand audio")
                    command = ""
                except sr.RequestError as e:
                    print("Could not request results; {0}".format(e))
                    command = ""

                retry_count = 0
                max_retries = 2

                while retry_count <= max_retries:
                    processed = process_command(command)
                    if processed:
                        break
                    else:
                        retry_count += 1
                        if retry_count <= max_retries:
                            speak("Please repeat your command")
                            print("Listening for your command again...")
                            with sr.Microphone() as source:
                                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                                print("Listening for command")
                            command = r.recognize_google(audio).strip().lower()
                            print("Retry command:",command)

        except Exception as e:
            print("Error; {0}".format(e))