import pyttsx3
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)   # pick first available voice

while True:
    text = input("Enter something to speak (or 'exit' to quit): ")
    if text.lower() == "exit":
        break
    engine.say(text)
    engine.runAndWait()