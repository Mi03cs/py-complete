"""
===========================
  pyttsx3 FULL DEMO SCRIPT
===========================
Author: Janson's Jarvis Project
Purpose: Demonstrate every key function, class, and feature of pyttsx3.
Library: pyttsx3 (Offline Text-to-Speech)
===========================
"""

import pyttsx3
import time

# -----------------------------------------
# 1️⃣ Engine Initialization
# -----------------------------------------
# pyttsx3.init() → creates a pyttsx3.Engine instance
engine = pyttsx3.init()

print("✅ Engine Initialized")

# -----------------------------------------
# 2️⃣ Get Available Voices
# -----------------------------------------
# engine.getProperty('voices') → returns a list of pyttsx3.voice.Voice objects
voices = engine.getProperty('voices')
print(f"\n🎙️ Total Voices Found: {len(voices)}")

for index, voice in enumerate(voices):
    print(f"{index}: {voice.name} | ID: {voice.id} | Lang: {voice.languages}")

# -----------------------------------------
# 3️⃣ Get & Set Voice
# -----------------------------------------
# engine.setProperty('voice', voice.id)
engine.setProperty('voice', voices[0].id)  # Default: Male
print(f"\n🎧 Current voice set to: {voices[0].name}")

# Try female voice if available
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)
    print(f"🎧 Switched to: {voices[1].name}")

# -----------------------------------------
# 4️⃣ Get & Set Speaking Rate
# -----------------------------------------
# Rate = words per minute (default ~200)
default_rate = engine.getProperty('rate')
print(f"\n🕒 Default rate: {default_rate}")

engine.setProperty('rate', 150)  # slower
engine.say("This is a slower speaking rate.")

engine.setProperty('rate', 220)  # faster
engine.say("This is a faster speaking rate.")

engine.setProperty('rate', default_rate)  # back to normal

# -----------------------------------------
# 5️⃣ Get & Set Volume
# -----------------------------------------
# Range: 0.0 (min) → 1.0 (max)
default_volume = engine.getProperty('volume')
print(f"🔊 Default volume: {default_volume}")

engine.setProperty('volume', 0.5)
engine.say("This is at half volume.")

engine.setProperty('volume', 1.0)
engine.say("This is at full volume.")

# -----------------------------------------
# 6️⃣ Queue Multiple Say Commands
# -----------------------------------------
# engine.say() adds text to a speech queue.
engine.say("Hello! I am Jarvis, your offline assistant.")
engine.say("I can speak multiple lines, one after another.")
engine.say("All these are queued before running the engine.")

# -----------------------------------------
# 7️⃣ Run Speech Queue
# -----------------------------------------
# engine.runAndWait() starts speaking all queued texts
print("\n▶️ Running queued speech...")
engine.runAndWait()

# -----------------------------------------
# 8️⃣ Save Speech to File
# -----------------------------------------
# engine.save_to_file(text, filename)
text_to_save = "This is an example of saving my speech as an audio file."
engine.save_to_file(text_to_save, 'pyttsx3_output.mp3')
engine.runAndWait()
print("💾 Audio saved as pyttsx3_output.mp3")

# -----------------------------------------
# 9️⃣ Pause, Resume, and Stop (Demonstration)
# -----------------------------------------
print("\n⏸ Demonstrating stop and resume...")
engine.say("Starting the demo of stop function.")
engine.runAndWait()

engine.say("This line will be stopped before it finishes.")
engine.stop()   # Immediately stops the current speech
print("⛔ Speech stopped manually.")

engine.say("Now I am resumed and working again.")
engine.runAndWait()

# -----------------------------------------
# 🔟 Get All Engine Properties
# -----------------------------------------
print("\n⚙️ Current Engine Properties:")
print(f"Voice: {engine.getProperty('voice')}")
print(f"Rate: {engine.getProperty('rate')}")
print(f"Volume: {engine.getProperty('volume')}")

# -----------------------------------------
# 1️⃣1️⃣ User Interaction Example
# -----------------------------------------
def user_tts():
    print("\n🎤 Interactive Mode (type 'exit' to quit):")
    while True:
        text = input("Enter text: ")
        if text.lower() == "exit":
            print("👋 Goodbye!")
            break
        engine.say(text)
        engine.runAndWait()

# Uncomment this line to test interaction
# user_tts()

# -----------------------------------------
# 1️⃣2️⃣ Clean Shutdown
# -----------------------------------------
# engine.endLoop() or engine.stop() can be used to gracefully end loop
engine.stop()
print("\n✅ pyttsx3 demo complete.")
