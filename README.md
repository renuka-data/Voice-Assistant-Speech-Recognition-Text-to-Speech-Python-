# Voice-Assistant-Speech-Recognition-Text-to-Speech-Python-
A simple Python-based voice assistant that listens to a user through a microphone, converts speech into text using Google Speech Recognition, and responds back using Text-to-Speech (TTS)
This project demonstrates real-time Human-Computer Interaction (HCI) using Speech AI.
1. Features: Captures live voice input from microphone
             Converts speech → text using Speech Recognition
             Speaks back the recognized sentence using Text-to-Speech
             Handles errors when speech is unclear or service unavailable
             Interactive real-time communication with user
2. Working: The system activates the microphone and asks the user to speak.
            User speech is captured as audio input.
            Google Speech Recognition API converts audio to text.
            The recognized text is printed on screen.
            The system repeats the same sentence using a voice engine.
            If speech is unclear → assistant gives an apology message.
Technologies Used: Python, speech_recognition – Speech-to-Text conversion, pyttsx3 – Text-to-Speech engine, pyaudio – Microphone audio capture
