from pathlib import Path

audio_file = Path("audio_samples/rec 1.m4a")

def get_audio_info():
    if audio_file.exists():
        print("Audio File:", audio_file.name)
        print("File Exists: True")
        print("File Size:", audio_file.stat().st_size, "bytes")
    else:
        print("Audio file not found!")

get_audio_info()