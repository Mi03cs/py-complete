"""
🎙️ Full SpeechRecognition Master Demo
Covers:
✅ Microphone & Audio File Input
✅ Google API (online)
✅ PocketSphinx (offline)
✅ Whisper Integration
✅ Noise Adjustment
✅ Multiple Languages
✅ Error Handling
✅ Background Listening
✅ Audio Chunk Reading
✅ Real-Time Command Example
"""

import speech_recognition as sr
import time

# --- INITIAL SETUP ---
r = sr.Recognizer()

# --- FUNCTION 1: LIST AVAILABLE MICROPHONES ---
def list_mics():
    print("\n🎧 Available Microphones:")
    for i, mic in enumerate(sr.Microphone.list_microphone_names()):
        print(f"{i}: {mic}")

# --- FUNCTION 2: RECORD FROM MICROPHONE (LIVE) ---
def mic_recognition():
    try:
        with sr.Microphone() as source:
            print("\n🎤 Adjusting for background noise...")
            r.adjust_for_ambient_noise(source, duration=2)
            print("🎙️ Speak now:")
            audio = r.listen(source, timeout=5)
            print("🔍 Recognizing...")

            # --- Google Recognition ---
            text = r.recognize_google(audio, language="en-US")
            print("✅ Google Result:", text)

    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    except sr.RequestError as e:
        print("🌐 API Request failed:", e)
    except sr.WaitTimeoutError:
        print("⏱️ Timeout: No speech detected.")

# --- FUNCTION 3: MULTI-LANGUAGE RECOGNITION ---
def multilingual_recognition(lang_code="ur-PK"):
    print(f"\n🌍 Testing language: {lang_code}")
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=2)
        print("Speak:")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio, language=lang_code)
        print(f"✅ Text ({lang_code}):", text)
    except Exception as e:
        print("Error:", e)

# --- FUNCTION 4: AUDIO FILE RECOGNITION ---
def file_recognition(path="voice.wav"):
    try:
        with sr.AudioFile(path) as source:
            print(f"\n📂 Reading file: {path}")
            audio = r.record(source)
        text = r.recognize_google(audio)
        print("✅ File Result:", text)
    except FileNotFoundError:
        print("❌ File not found.")
    except Exception as e:
        print("Error:", e)

# --- FUNCTION 5: OFFLINE (POCKETSPHINX) ---
def offline_recognition(path="voice.wav"):
    try:
        with sr.AudioFile(path) as source:
            audio = r.record(source)
        print("\n💻 Running offline recognition (PocketSphinx)...")
        text = r.recognize_sphinx(audio)
        print("✅ Offline Result:", text)
    except Exception as e:
        print("❌ Offline recognition failed:", e)

# --- FUNCTION 6: WHISPER INTEGRATION ---
def whisper_recognition(path="voice.wav"):
    try:
        with sr.AudioFile(path) as source:
            audio = r.record(source)
        print("\n🤖 Using Whisper model (faster_whisper / openai)...")
        text = r.recognize_whisper(audio, model="base")
        print("✅ Whisper Result:", text)
    except Exception as e:
        print("⚠️ Whisper failed:", e)

# --- FUNCTION 7: BACKGROUND LISTENING ---
def background_listening():
    print("\n🎧 Background listening started (Ctrl+C to stop)...")

    def callback(recognizer, audio):
        try:
            result = recognizer.recognize_google(audio)
            print(f"🎤 Heard: {result}")
        except sr.UnknownValueError:
            print("...Noise or silence detected...")
        except sr.RequestError:
            print("🌐 Network error")

    stop = r.listen_in_background(sr.Microphone(), callback)
    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        stop(wait_for_stop=False)
        print("🛑 Background listening stopped.")

# --- FUNCTION 8: CHUNK BASED PROCESSING ---
def chunk_reading(path="long_audio.wav"):
    print("\n🎞️ Reading long audio in chunks...")
    with sr.AudioFile(path) as source:
        total_dur = source.DURATION if hasattr(source, "DURATION") else 30
        offset = 0
        while offset < total_dur:
            audio = r.record(source, offset=offset, duration=10)
            try:
                text = r.recognize_google(audio)
                print(f"[{offset}-{offset+10}s] → {text}")
            except:
                print(f"[{offset}-{offset+10}s] → (unrecognized)")
            offset += 10

# --- FUNCTION 9: SIMPLE VOICE COMMAND EXAMPLE ---
def voice_command():
    with sr.Microphone() as source:
        print("\n🎙️ Say a command (e.g., 'open browser'):")
        audio = r.listen(source)
    try:
        cmd = r.recognize_google(audio).lower()
        print("Command:", cmd)
        if "open browser" in cmd:
            print("🌐 Opening browser (demo)")
        elif "exit" in cmd:
            print("👋 Exiting...")
        else:
            print("⚙️ Unknown command")
    except Exception as e:
        print("Error:", e)

# --- MAIN MENU ---
if __name__ == "__main__":
    print("\n===== 🎙️ SPEECHRECOGNITION MASTER DEMO =====")
    print("1️⃣  List Microphones")
    print("2️⃣  Live Recognition (Mic)")
    print("3️⃣  Multilingual (e.g. Urdu)")
    print("4️⃣  From Audio File")
    print("5️⃣  Offline (PocketSphinx)")
    print("6️⃣  Whisper Model")
    print("7️⃣  Background Listening")
    print("8️⃣  Chunk Reading (Long File)")
    print("9️⃣  Voice Command Mode")
    print("0️⃣  Exit")

    while True:
        choice = input("\n🔹 Enter your choice (0-9): ").strip()
        if choice == "1": list_mics()
        elif choice == "2": mic_recognition()
        elif choice == "3": multilingual_recognition()
        elif choice == "4": file_recognition()
        elif choice == "5": offline_recognition()
        elif choice == "6": whisper_recognition()
        elif choice == "7": background_listening()
        elif choice == "8": chunk_reading()
        elif choice == "9": voice_command()
        elif choice == "0":
            print("Exiting program...")
            break
        else:
            print("Invalid choice.")
