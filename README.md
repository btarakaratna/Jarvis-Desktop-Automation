# 🤖 Jarvis – Voice Controlled Desktop Automation Assistant

Jarvis is a Python-based voice assistant capable of performing desktop automation tasks such as opening applications, controlling the browser, playing music, and executing smart task automation using voice commands.

This project demonstrates how voice recognition can be integrated with Python to control and automate tasks on a computer.

---

# 🚀 Features

## 🎙 Voice Recognition
- Continuous listening using microphone
- Converts speech to text
- Cleans and processes commands

---

## 🎵 Music Control
Jarvis can play songs from a custom music library.

Example commands:

```
play paradise
play buttabomma
play shape of you
```

Songs are stored in `musicLibrary.py`.

---

## 🌐 Browser Automation

Jarvis can search the web using voice commands.

Example commands:

```
search machine learning roadmap
search python automation
```

This opens Google search automatically.

---

## 🖥 Application Control

Jarvis can manage running applications.

Example commands:

```
close chrome
close notepad
is chrome running
```

Features:
- Detect running applications
- Close running programs

---

## ⚙ Smart Task Automation

### Coding Mode

Command:

```
coding mode
```

Jarvis automatically opens:
- Chrome
- GitHub
- VS Code

---

### Meeting Mode

Command:

```
meeting mode
```

Jarvis automatically opens:
- Gmail
- Notepad
- Zoom (if installed)

---

## ⏰ Utilities

Jarvis can tell:

```
what is the time
what is today's date
```

---

# 🛠 Technologies Used

- Python
- SpeechRecognition
- pyttsx3
- psutil
- webbrowser
- os
- datetime

---

# 📦 Installation

Clone the repository

```
git clone https://github.com/btarakaratna/Jarvis-Desktop-Automation.git
```

Navigate to the project folder

```
cd Jarvis-Desktop-Automation
```

Install dependencies

```
pip install speechrecognition pyttsx3 psutil
```

---

# ▶ Run the Project

```
python main.py
```

---

# 🎤 Example Voice Commands

```
play paradise
search artificial intelligence
coding mode
meeting mode
close chrome
what is the time
stop
```

---

# 📁 Project Structure

```
Jarvis-Desktop-Automation
│
├── main.py
├── musicLibrary.py
└── README.md
```

---

# 🧠 Future Improvements

Planned upgrades for Jarvis:

- AI conversational assistant
- File system automation
- Volume control
- Screenshot automation
- GUI interface
- Wake word detection

---

# 👨‍💻 Author

Taraka Ratna  
GitHub: https://github.com/btarakaratna

---

⭐ If you like this project, consider giving it a star.