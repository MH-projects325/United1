from faster_whisper import WhisperModel
import numpy as np

model = WhisperModel("tiny", compute_type="int8")


def transcribe(audio):

    audio = audio.astype(np.float32) / 32768.0

    segments, _ = model.transcribe(audio)

    text = ""

    for s in segments:
        text += s.text

    return text.strip()