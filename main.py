import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
import re
import os
import psutil
from datetime import datetime

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def clean_command(cmd):
    cmd = cmd.lower()
    cmd = re.sub(r"(jarvis|service|please)", "", cmd)
    cmd = re.sub(r"[^\w\s]", "", cmd)
    return cmd.strip()

# -------------------------
# APPLICATION CONTROL
# -------------------------

def is_app_running(app_name):
    for proc in psutil.process_iter(['name']):
        try:
            if app_name.lower() in proc.info['name'].lower():
                return True
        except:
            pass
    return False

def close_app(app_name):
    for proc in psutil.process_iter(['name']):
        try:
            if app_name.lower() in proc.info['name'].lower():
                proc.kill()
                return True
        except:
            pass
    return False

# -------------------------
# SMART TASK AUTOMATION
# -------------------------

def coding_mode():
    speak("Starting coding mode")
    os.startfile("chrome")
    webbrowser.open("https://github.com")
    try:
        os.startfile("code")  # VS Code
    except:
        speak("VS Code not found")

def meeting_mode():
    speak("Starting meeting mode")
    webbrowser.open("https://mail.google.com")
    try:
        os.startfile("notepad")
    except:
        pass
    try:
        os.startfile("zoom")
    except:
        speak("Zoom not found")

# -------------------------

speak("Initializing Jarvis")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=4, phrase_time_limit=6)

        raw_command = recognizer.recognize_google(audio)
        command = clean_command(raw_command)

        print("You said:", raw_command)
        print("Processed:", command)

        # STOP
        if command in ["stop", "exit", "quit"]:
            speak("Goodbye!")
            break

        # TIME
        if "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")
            continue

        # DATE
        if "date" in command or "today" in command:
            today_date = datetime.now().strftime("%A, %d %B %Y")
            speak(f"Today's date is {today_date}")
            continue

        # CLOSE APPLICATION
        if command.startswith("close"):
            app = command.replace("close", "").strip()
            if close_app(app):
                speak(f"Closed {app}")
            else:
                speak(f"{app} is not running")
            continue

        # CHECK IF APP RUNNING
        if command.startswith("is"):
            app = command.replace("is", "").replace("running", "").strip()
            if is_app_running(app):
                speak(f"Yes, {app} is running")
            else:
                speak(f"No, {app} is not running")
            continue

        # SMART MODES
        if "coding mode" in command:
            coding_mode()
            continue

        if "meeting mode" in command:
            meeting_mode()
            continue

        # BROWSER SEARCH
        if command.startswith("search"):
            query = command.replace("search", "").strip()
            speak(f"Searching for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
            continue

        # PLAY SONG
        if command.startswith("play"):
            requested_song = command.replace("play", "").strip()

            for song_name in musicLibrary.songs:
                if requested_song in song_name:
                    speak(f"Playing {song_name}")
                    webbrowser.open(musicLibrary.songs[song_name])
                    break
            else:
                speak("Song not found")
            continue

        speak("I did not understand")

    except sr.WaitTimeoutError:
        print("No speech detected")

    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError as e:
        print("API error:", e)