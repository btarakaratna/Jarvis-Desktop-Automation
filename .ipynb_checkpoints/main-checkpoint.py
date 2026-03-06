import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
import re
import os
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
    cmd = re.sub(r"[^\w\s]", "", cmd)  # remove punctuation completely
    return cmd.strip()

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

        # 🛑 STOP
        if command in ["stop", "exit", "quit"]:
            speak("Goodbye!")
            print("Program stopped")
            break

        # ⏰ TIME (ABSOLUTE PRIORITY)
        if any(word in command for word in ["time", "current time"]):
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")
            continue

        # 📅 DATE (ABSOLUTE PRIORITY)
        if any(word in command for word in ["date", "today"]):
            today_date = datetime.now().strftime("%A, %d %B %Y")
            speak(f"Today's date is {today_date}")
            continue

        # 🌐 GOOGLE
        if "google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
            continue

        # 📧 GMAIL
        if "gmail" in command:
            speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")
            continue

        # ▶️ YOUTUBE
        if "youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
            continue

        # 🧭 CHROME
        if "chrome" in command:
            speak("Opening Chrome")
            os.startfile("chrome")
            continue

        # 🖥️ THIS PC
        if "this pc" in command or "file explorer" in command or "my computer" in command:
            speak("Opening This PC")
            os.startfile("explorer")
            continue

        # 🎵 PLAY SONG
        if command.startswith("play"):
            song = command.replace("play", "").strip()
            if song in musicLibrary.songs:
                speak(f"Playing {song}")
                webbrowser.open(musicLibrary.songs[song])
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
