import speech_recognition as sr
import pyttsx3
# Initialize Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('rate', 150)
def speak(text):
    engine.say(text)
    engine.runAndWait()
# Initialize Speech Recognizer
recognizer = sr.Recognizer()
with sr.Microphone() as source:
    print("Speak now...")
    speak("Please speak now")
    
    audio = recognizer.listen(source)
try:
    text = recognizer.recognize_google(audio)
    print("You said:", text)
    
    speak("You said " + text)
except sr.UnknownValueError:
    print("Could not understand audio")
    speak("Sorry, I could not understand")
except sr.RequestError:
    print("Speech service error")
    speak("Speech service is unavailable")