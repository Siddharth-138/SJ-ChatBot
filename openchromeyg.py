import speech_recognition as sr
import pyttsx3
import webbrowser
import urllib.parse

# Initialize text-to-speech
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize speech recognizer
recognizer = sr.Recognizer()

while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        # command = recognizer.recognize_google(audio).lower()
        command = "open chrome and search for sih2024problem statement"
        print(f"You said: {command}")

        if command.startswith("open chrome and search for"):
            search_query = command.replace("open chrome and search for", "").strip()
            if search_query:
                speak(f"Searching for {search_query} in Chrome")
                encoded_query = urllib.parse.quote(search_query)  # URL encode
                chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"
                webbrowser.get(chrome_path).open(f"https://www.google.com/search?q={encoded_query}")
                break
            else:
                speak("What should I search for?")

        elif "exit" in command:
            speak("Goodbye!")
            break

        else:
            speak("I didn't understand the command.")

    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
