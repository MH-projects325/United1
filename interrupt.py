from speak import stop_speaking


def check_interrupt(text):

    text = text.lower()

    if "stop" in text or "shut up" in text:
        stop_speaking()
        return True

    return False