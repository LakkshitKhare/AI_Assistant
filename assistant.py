import speech_recognition as sr
import pyttsx3
import datetime
import google.generativeai as genai
from dotenv import load_dotenv
import os

recognizer = sr.Recognizer()
load_dotenv()


def answer_query():
    speak("What is your question?")
    question = listen_for_command()
    if question is None or question.strip() == "":
        speak("I didn't catch your question. Please try again.")
        answer_query()
    
    genai.configure( api_key = os.getenv('GEMINI_API_KEY'))
    generation_config = {
        'max_output_tokens': 1024,
    }
    print("LOLA is thinking...")
    model = genai.GenerativeModel('gemini-2.5-pro', generation_config=generation_config)
    response = model.generate_content(f"answer in less than 50 words : {question}")
    
    
    if question:
        speak(response.text)
        print("The assitant's answer maybe outdated mostly as older model is used")
        speak("If you want to continue asking questions, please say 'continue', else say 'stop'")
        listener = listen_for_command()
        return listener
                



def speak(text):
    print(f"LOLA: {text}")
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  
    engine.say(text)
    engine.runAndWait()

def listen_for_command():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source,duration=1)
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        print(f"User: {command}")
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return ""
def open_website(site):
    import webbrowser
    webbrowser.open(site)

def user_name():
    speak("What is your name?")
    global name 
    name = listen_for_command()
    if name:
        speak(f"Hello {name}! Nice to meet you.")
    else:
        speak("I didn't catch your name. Can you try again please?")
        user_name()

def introduction():
    speak("Hello! My name is LOLA the virtual assistant that lives in your computer. I was built by using Python and I can help you with not so many tasks but I am learning and getting enhanced by the day. I can tell you the current time and date, open websites for you, and answer your questions to the best of my ability. I was developed by Lakkshit Khare.")
    speak("(P.S. I am still a work in progress, so please bear with me if I make any mistakes or if I can't help you with something.)")
    speak("I hope this introduction helps you understand a bit about me.)")
    speak("Please contact Lakkshit Khare for any issues or suggestions. I am sure he would love to hear from you!")
def run_assistant():
    speak("Hello! My name is LOLA the assistant.")
    user_name()
    speak(f"Let me introduce myself {name}.")
    introduction()
    speak("How can I assist you today?")
    while True:
        command = listen_for_command()
        if "hello" in command:
            speak(f"Hello {name}! How can I help you?")
        elif "time" in command:
            now = datetime.datetime.now().strftime("%H:%M")
            speak(f"The current time is {now} hours")
        elif "exit" in command or "bye" in command:
            speak("Good bye! Have a nice day!")
            break
        elif "date" in command:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {today}")
        elif "open" in command:
            site = command.split("open ")[-1]
            speak(f"Opening {site}")
            open_website(f"http://{site}.com")
        elif 'your name' in command:
            speak("My name is LOLA, your personal assistant.")
        elif 'my name' in command:
            speak(f"Your name is {name}.")
        elif 'answer' or 'question' in command:
            answer_query()
            if 'continue' in answer_query():
                speak(f"What is your next question? {name}")
                answer_query()
            elif 'stop' in answer_query():
                speak("Alright, if you need anything else, just ask!")
                
        else:
            speak("I am sorry, I can't help with that.")
if __name__ == "__main__":
    run_assistant()