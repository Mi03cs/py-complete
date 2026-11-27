import os
import sys
import json
import wave
import pyaudio
from datetime import datetime
from vosk import Model, KaldiRecognizer, SpkModel, SetLogLevel, GpuInit, GpuThreadInit

# ===================== CONFIG ======================
MODEL_PATH = r"E:\Py Tutroial\Learn\vosk-model\vosk-model-small-en-in-0.4"  # Change path if needed
SPK_MODEL_PATH = r"E:\Py Tutroial\Learn\vosk-model\vosk-model-small-en-in-0.4>"  # Optional
AUDIO_RATE = 16000
OUTPUT_DIR = "transcripts"
os.makedirs(OUTPUT_DIR, exist_ok=True)
SetLogLevel(0)
# ===================================================


def record_audio(filename="record.wav", duration=5):
    """Record audio from microphone"""
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=AUDIO_RATE,
                    input=True, frames_per_buffer=8000)
    print(f"🎙️ Recording for {duration} seconds...")
    frames = []
    for _ in range(0, int(AUDIO_RATE / 8000 * duration)):
        data = stream.read(8000)
        frames.append(data)
    stream.stop_stream()
    stream.close()
    p.terminate()

    wf = wave.open(filename, 'wb')
    wf.setnchannels(1)
    wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
    wf.setframerate(AUDIO_RATE)
    wf.writeframes(b''.join(frames))
    wf.close()
    print(f"✅ Audio saved: {filename}")
    return filename


def transcribe_audio(file_path, use_spk=False):
    """Transcribe audio file with Vosk"""
    if not os.path.exists(MODEL_PATH):
        print("❌ Model path not found!")
        return

    print("🔄 Loading model...")
    model = Model(MODEL_PATH)
    spk = SpkModel(SPK_MODEL_PATH) if use_spk else None
    rec = KaldiRecognizer(model, spk, AUDIO_RATE) if use_spk else KaldiRecognizer(model, AUDIO_RATE)

    wf = wave.open(file_path, "rb")
    results = []
    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            part_result = json.loads(rec.Result())
            results.append(part_result)
    final_result = json.loads(rec.FinalResult())
    results.append(final_result)
    wf.close()

    text = " ".join([r.get('text', '') for r in results])
    output_file = os.path.join(OUTPUT_DIR, f"transcript_{datetime.now().strftime('%H%M%S')}.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"\n📝 Transcription saved → {output_file}")
    print(f"\n💬 Recognized Text:\n{text}\n")


def show_model_info():
    """Display model info"""
    print("\n📦 MODEL INFO")
    print(f"Model Path: {MODEL_PATH}")
    print(f"Speaker Model: {os.path.exists(SPK_MODEL_PATH)}")
    print(f"Sample Rate: {AUDIO_RATE} Hz\n")


def enable_gpu():
    """Try to enable GPU"""
    try:
        GpuInit()
        GpuThreadInit()
        print("⚙️ GPU initialized successfully!")
    except Exception as e:
        print("❌ GPU not available:", e)


def main_menu():
    """Main CLI"""
    while True:
        print("\n=== 🎧 VOSK PRO STT CLI ===")
        print("1️⃣ Record & Transcribe")
        print("2️⃣ Transcribe Existing Audio File")
        print("3️⃣ Enable GPU (if available)")
        print("4️⃣ Show Model Info")
        print("5️⃣ Exit")

        choice = input("Select option: ").strip()

        if choice == "1":
            file = record_audio(duration=int(input("Enter duration (sec): ")))
            transcribe_audio(file)
        elif choice == "2":
            path = input("Enter path to .wav file: ").strip('"')
            transcribe_audio(path)
        elif choice == "3":
            enable_gpu()
        elif choice == "4":
            show_model_info()
        elif choice == "5":
            print("👋 Exiting...")
            sys.exit()
        else:
            print("⚠️ Invalid choice!")


if __name__ == "__main__":
    main_menu()
