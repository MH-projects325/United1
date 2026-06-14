from wakeword_listener import listen_for_wakeword
from listen import listen
from brain import ask_united1
from speak import speak, stop_speaking
from commands import run_command

print("United1 online.")
speak("United1 online.")

while True:

    # 1. WAIT FOR WAKE WORD
    listen_for_wakeword()

    # 2. INTERRUPT ANY CURRENT SPEECH (JARVIS BEHAVIOR)
    stop_speaking()

    speak("Yes?")

    # 3. LISTEN FOR USER COMMAND
    user = listen(duration=4)

    if not user:
        continue

    print("You:", user)

    user = user.lower()

    # 4. GLOBAL INTERRUPT COMMAND
    if "stop" in user or "shut up" in user:
        stop_speaking()
        continue

    # 5. RUN LOCAL COMMANDS FIRST (FAST PATH)
    command_response = run_command(user)

    if command_response:
        print("United1:", command_response)
        speak(command_response)
        continue

    # 6. FALLBACK TO AI (Ollama / phi3)
    response = ask_united1(user)

    if response:
        response = response.strip()[:200]

        print("United1:", response)
        speak(response)