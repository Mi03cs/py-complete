import os
import subprocess

# Folder jisme videos hain
video_folder = r"E:\Videos"

# Audio output folder ka path
audio_folder = os.path.join(video_folder, "Audio")

# Agar "Audio" folder exist nahi karta to create kar do
os.makedirs(audio_folder, exist_ok=True)

# Supported video formats
video_extensions = (".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv")

# Agar ffmpeg PATH me nahi hai to full path specify karo (yahan apna ffmpeg.exe ka path daal do)
ffmpeg_path = "ffmpeg"   # e.g. r"C:\ffmpeg\bin\ffmpeg.exe"

# Loop through files in video folder
for filename in os.listdir(video_folder):
    if filename.lower().endswith(video_extensions):
        video_path = os.path.join(video_folder, filename)
        audio_path = os.path.join(audio_folder, os.path.splitext(filename)[0] + ".mp3")

        # ffmpeg command run karo
        command = [
            ffmpeg_path, "-i", video_path, "-vn", "-acodec", "mp3", "-ab", "192k", "-ar", "44100", audio_path, "-y"
        ]

        print(f"Converting: {filename} → {os.path.basename(audio_path)}")
        subprocess.run(command)

print("✅ Conversion complete!")
 