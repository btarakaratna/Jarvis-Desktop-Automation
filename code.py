import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "23a10fa4aa264898b7e6474919fe0c04"

def speak(text):
    engine.say(text)
    engine.runAndWait()

speak("Initializing Jarvis")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source,
                timeout=4,
                phrase_time_limit=6
            )

        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)

        # 🔹 REMOVE 'jarvis' IF PRESENT
        if command.startswith("jarvis "):
            command = command.replace("jarvis ", "").strip()

        # 🔹 STOP
        if command in ["stop", "exit", "quit"]:
            speak("Goodbye!")
            print("Program stopped")
            break

        # 🔹 PLAY SONG
        elif command.startswith("play "):
            song_name = command.replace("play ", "").strip()

            if song_name in musicLibrary.songs:
                speak(f"Playing {song_name}")
                webbrowser.open(musicLibrary.songs[song_name])
            else:
                speak("Sorry, I don't have that song")

        # 🔹 OPEN YOUTUBE
        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        # 🔹 OPEN GOOGLE
        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # 🔹 OPEN GMAIL
        elif "open gmail" in command:
            speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")

        # 🔹 OPEN TTD
        elif "open ttd" in command:
            speak("Opening TTD website")
            webbrowser.open("https://ttdevasthanams.ap.gov.in")

        else:
            speak("I didn't understand that command")

    except sr.WaitTimeoutError:
        print("No speech detected (timeout)")

    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError as e:
        print("API error:", e)
