import edge_tts
import asyncio
import os
import time

# Function to play audio automatically
def play_audio(file_path):
    if os.name == 'nt':  # Windows
        os.system(f'start {file_path}')
    else:  # Linux / macOS
        os.system(f'afplay {file_path}' if os.name == 'darwin' else f'xdg-open {file_path}')

async def compare_models():
    text = "Assalam o Alaikum! Welcome to Edge TTS demo. Ye text Urdu aur English dono mein ha"

    # Voices
    normal_voice = "ur-PK-AsadNeural"
    turbo_voice = "en-US-NovaTurboMultilingualNeural"  # Prefix sahi hona chahiye


    # Output files
    normal_file = "normal_model.mp3"
    turbo_file = "turbo_model.mp3"

    # Intro
    print("\n============================")
    print("🎤 EDGE TTS REAL-TIME COMPARISON")
    print("============================\n")
    print("🧠 STEP 1: Understanding the models:")
    print(" - Normal Neural Model: Standard language-specific voice, stable pronunciation")
    print(" - Turbo Multilingual Model: Expressive, supports multiple languages, natural tone\n")
    time.sleep(3)

    # Generate Normal voice
    print("🗣️ STEP 2: Generating Normal Model voice...")
    normal_tts = edge_tts.Communicate(text, voice=normal_voice)
    await normal_tts.save(normal_file)
    print(f"✅ Saved: {normal_file}")
    print("🔊 Playing Normal Model voice...")
    play_audio(normal_file)
    time.sleep(8)  # Wait for audio to play

    # Generate Turbo voice
    print("\n⚡ STEP 3: Generating Turbo Multilingual Model voice...")
    turbo_tts = edge_tts.Communicate(text, voice=turbo_voice)
    await turbo_tts.save(turbo_file)
    print(f"✅ Saved: {turbo_file}")
    print("🔊 Playing Turbo Multilingual Model voice...")
    play_audio(turbo_file)
    time.sleep(8)  # Wait for audio to play

    # Comparison summary
    print("\n============================")
    print("✅ COMPARISON SUMMARY")
    print("============================")
    print("🔹 Normal Model:")
    print("   - Stable Urdu pronunciation")
    print("   - English pronunciation thodi robotic")
    print("   - Suitable for simple single-language TTS\n")
    print("🔹 Turbo Multilingual Model:")
    print("   - Expressive, natural voice")
    print("   - Urdu + English smoothly combined")
    print("   - Best for multilingual or expressive narration\n")
    print("🎧 Tip: Listen carefully to notice the tonal differences!\n")

# Run the async function
asyncio.run(compare_models())
files = ["normal_model.mp3", "turbo_model.mp3"]
for file in files:
    if os.path.exists(file):
        os.remove(file)
        print(f"🗑️ Deleted: {file}")

print(dir(edge_tts))