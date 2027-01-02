from pathlib import Path
from mutagen.mp4 import MP4

audio_file = Path("audio_samples/rec 1.m4a")
print("Audio Format:", audio_file.suffix)
output_file = Path("audio_samples/rec_1_mono.wav")

def get_audio_info():
    try:
        if audio_file.exists():
            print("Audio File:", audio_file.name)
            print("File Extension:", audio_file.suffix)
            print("File Exists: True")
            print("File Size:", audio_file.stat().st_size, "bytes")

            audio = MP4(audio_file)

            duration = audio.info.length
            print("Audio Duration:", round(duration, 2), "seconds")

            print("Sample Rate:", audio.info.sample_rate,"Hz")
            print("Channels:",audio.info.channels)

        else:
            print("Audio file not found!")

    except (PermissionError, OSError) as error:
        print("File error:", error)


get_audio_info()