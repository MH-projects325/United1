import pyttsx3
import threading

engine = pyttsx3.init()
engine.setProperty('rate', 180)

speaking = False
stop_flag = False


def _speak(text):

    global speaking, stop_flag

    speaking = True
    stop_flag = False

    engine.say(text)
    engine.runAndWait()

    speaking = False


def speak(text):

    global speaking

    # if already speaking → STOP FIRST (important upgrade)
    stop_speaking()

    thread = threading.Thread(target=_speak, args=(text,))
    thread.start()


def stop_speaking():

    global engine, stop_flag, speaking

    stop_flag = True

    try:
        engine.stop()
    except:
        pass

    speaking = False