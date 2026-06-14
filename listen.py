import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

model = WhisperModel("tiny", compute_type="int8")

RATE = 16000


def listen(duration=3):

    print("Listening...")

    audio = sd.rec(
        int(duration * RATE),
        samplerate=RATE,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write("input.wav", RATE, audio)

    segments, _ = model.transcribe("input.wav")

    text = ""

    for s in segments:
        text += s.text

    return text.strip()