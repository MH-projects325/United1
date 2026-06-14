from speak import stop_speaking
import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
from wakeword_engine import detect

model = WhisperModel("tiny", compute_type="int8")

RATE = 16000
BLOCK = 8000


def listen_for_wakeword():

    print("Listening for 'Hey United'...")

    buffer = []

    with sd.InputStream(
        samplerate=RATE,
        channels=1,
        dtype="int16",
        blocksize=BLOCK
    ) as stream:

        while True:

            audio, _ = stream.read(BLOCK)
            buffer.append(np.squeeze(audio))

            if len(buffer) > 3:

                audio_chunk = np.concatenate(buffer)
                buffer = []

                audio_chunk = audio_chunk.astype(np.float32) / 32768.0

                segments, _ = model.transcribe(audio_chunk)

                text = ""

                for s in segments:
                    text += s.text

                text = text.lower().strip()

                print("Heard:", text)

                if detect(text):
                    stop_speaking()  # 🔥 THIS IS THE REAL JARVIS BEHAVIOR

                    print("WAKE WORD: HEY UNITED")

                    return