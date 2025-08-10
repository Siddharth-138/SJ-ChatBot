import speech_recognition as sr
import pyttsx3
import webbrowser
import os

# Initialize TTS
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize STT
recognizer = sr.Recognizer()

while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        # command = recognizer.recognize_google(audio).lower()
        command = "open youtube"
        print(f"You said: {command}")

        if "open youtube" in command:
            speak("Opening YouTube")
            # Open YouTube in default browser
            webbrowser.open("https://www.youtube.com")
            break

        elif "exit" in command:
            speak("Goodbye!")
            break

        else:
            speak("I didn't understand the command.")

    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
