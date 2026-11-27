import whisper
import sounddevice as sd
import numpy as np
import tempfile
import os

# Load Whisper model
print("🔄 Loading Whisper model (base)...")
model = whisper.load_model("base")

# Helper: Record voice
def record_audio(duration=5, fs=16000):
    print(f"🎙️ Recording for {duration} seconds...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="float32")
    sd.wait()
    print("✅ Recording done!")
    return np.squeeze(audio)

# Helper: Save recorded audio to file
def save_audio(audio_data, filename="temp.wav", fs=16000):
    import soundfile as sf
    sf.write(filename, audio_data, fs)
    return filename

# Menu system
def main_menu():
    while True:
        print("\n=== 🎧 Whisper Offline CLI ===")
        print("1️⃣ Record & Play Audio")
        print("2️⃣ Detect Language")
        print("3️⃣ Transcribe Speech → Text")
        print("4️⃣ Show Mel Spectrogram Info")
        print("5️⃣ Exit")
        choice = input("\nSelect option: ")

        if choice == "1":
            audio = record_audio()
            sd.play(audio, 16000)
            sd.wait()
            print("🔊 Played back your recording!")

        elif choice == "2":
            audio = record_audio()
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                save_audio(audio, tmp.name)
                mel = whisper.load_audio(tmp.name)
                mel = whisper.pad_or_trim(mel)  # ✅ Important fix
                mel = whisper.log_mel_spectrogram(mel).to(model.device)
                _, probs = model.detect_language(mel)
                lang = max(probs, key=probs.get)
                print(f"🧠 Detected Language: {lang}")
                tmp.close()
                os.remove(tmp.name)


        elif choice == "3":
            audio = record_audio()
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                save_audio(audio, tmp.name)
                result = model.transcribe(tmp.name)
                print("\n📝 Transcription Result:")
                print(result["text"])
                os.remove(tmp.name)

        elif choice == "4":
            audio = record_audio()
            mel = whisper.log_mel_spectrogram(audio)
            print(f"📊 Mel shape: {mel.shape}")
            print("✅ Spectrogram generated (used internally for AI inference).")

        elif choice == "5":
            print("👋 Exiting Whisper CLI.")
            break

        else:
            print("⚠️ Invalid choice! Try again.")

if __name__ == "__main__":
    main_menu()
