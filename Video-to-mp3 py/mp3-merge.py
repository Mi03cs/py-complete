import os
import subprocess

# MP3 files ka folder path
mp3_folder = r"E:\Videos\Audio"

# Output merged file ka naam
output_file = os.path.join(mp3_folder, "merged_audio.mp3")

# Temp file banayenge jisme sab mp3 ka list hoga
list_file = os.path.join(mp3_folder, "file_list.txt")

# Sab mp3 files ko folder se read karo
mp3_files = [f for f in os.listdir(mp3_folder) if f.lower().endswith(".mp3")]

# Agar koi mp3 file nahi hai to exit
if not mp3_files:
    print("❌ No MP3 files found in folder!")
    exit()

# Files ko sort kar lo (taake order me merge ho)
mp3_files.sort()

# Text file banani hai jisme sab mp3 ka path ho
with open(list_file, "w", encoding="utf-8") as f:
    for mp3 in mp3_files:
        file_path = os.path.join(mp3_folder, mp3)
        f.write(f"file '{file_path}'\n")

# FFmpeg command chalani hai concat ke liye
command = [
    "ffmpeg", "-f", "concat", "-safe", "0",
    "-i", list_file, "-c", "copy", output_file, "-y"
]

print("🔄 Merging all MP3 files...")
subprocess.run(command)

# Cleanup (list file delete kar do)
os.remove(list_file)

print(f"✅ Merging complete! Output file saved as: {output_file}")
