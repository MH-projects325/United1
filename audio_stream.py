import sounddevice as sd
import numpy as np

RATE = 16000
BLOCK = 8000  # ~0.5 sec chunks


class AudioStream:

    def __init__(self):
        self.stream = sd.InputStream(
            samplerate=RATE,
            channels=1,
            dtype="int16",
            blocksize=BLOCK
        )

    def generator(self):

        with self.stream:

            while True:
                audio, _ = self.stream.read(BLOCK)
                yield np.squeeze(audio)