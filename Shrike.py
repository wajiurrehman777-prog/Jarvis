import speech_recognition as sr
import pyttsx3
import openai
import os

# --- CONFIGURATION ---
# Replace 'your-api-key-here' with your actual DeepSeek R1 API Key
client = openai.OpenAI(
    api_key="your-api-key-here",
    base_url="https://api.deepseek.com"
)

# Initialize Voice
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # 0 for male, 1 for female


def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)  # Google handles multi-language well
        print(f"You said: {query}\n")
        return query
    except Exception:
        return "None"


def ask_deepseek(prompt):
    try:
        response = client.chat.completions.create(
            model="deepseek-reasoner",  # This is R1
            messages=[
                {"role": "system",
                 "content": "You are Jarvis, a helpful AI assistant. You can speak any language. Keep responses concise for voice interaction."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Sorry, I had an error: {e}"


def execute_command(command):
    command = command.lower()

    # PC Control Examples
    if "open notepad" in command:
        speak("Opening Notepad for you.")
        os.system("notepad.exe")
    elif "open calculator" in command:
        speak("Right away.")
        os.system("calc.exe")
    elif "goodbye" in command or "exit" in command:
        speak("Shutting down systems. Goodbye.")
        exit()
    else:
        # If it's not a PC command, ask DeepSeek for information
        answer = ask_deepseek(command)
        speak(answer)


# --- MAIN LOOP ---
if __name__ == "__main__":
    speak("Systems online. How can I help you today?")
    while True:
        user_input = listen()
        if user_input != "None":
            execute_command(user_input)