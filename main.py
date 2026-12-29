import speech_recognition as sr
import webbrowser
import pyttsx3 as p
import musicLibrary
import sys
import requests
from google import genai
from google.genai import types
import os

client = genai.Client()  # reads GEMINI_API_KEY

'''
For gemini-3.8-flash, which I put in your code, the limit is small: about 5 requests per minute and 20 per day.

gemini-3.5-flash-lite, which gets about 15 per minute and 500 per day:

'''
chat = client.chats.create(
    # model="gemini-3.8-flash",
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are Jarvis, a voice assistant. "
        "Reply in one or two short sentences, without markdown."
    ),
)

def askAI(question):
    try:
        response = chat.send_message(question)
        return response.text
    except Exception as e:
        print(f"AI error: {e}")
        return "Sorry, I could not get an answer."

recognizer= sr.Recognizer()
# ttsx=p.init()
newsapi="7c9d1f923c4648f2baf29f35f85bab6b"
newsapi = os.getenv("NEWS_API_KEY")


def speak(text):
    engine = p.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open wikipedia" in c.lower():
        webbrowser.open("https://wikipedia.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link = musicLibrary.music.get(song)
        if link:
            speak(f"Playing {song}")
            webbrowser.open(link)
        else:
            speak(f"Sorry, I don't have {song}")

    elif c.lower() == "go to sleep":
        print("Going to sleep....\nGoodbye!")
        speak("Going to sleep. Goodbye!")
        sys.exit()
    elif "news" in c.lower():
        r = requests.get(
        "https://newsapi.org/v2/top-headlines",
        params={"country": "us", "pageSize": 5, "apiKey": newsapi},
        )
        if r.status_code == 200:
            # data=r.json()
            articles=r.json().get('articles',[])
            if not articles:
                speak("i cou;d not find any news")
            for article in articles:
                speak(article['title'])
        else:
            print(r.status_code, r.text)
            speak("Sorry, I could not fetch the news")

    else:
        answer = askAI(c)
        print("Jarvis:", answer)
        speak(answer)

    print(c)



if __name__=="__main__":
    speak("Initializing Jarvis.... ")
    while True:

        #Listen for key wword-> google to wakeup
        r=sr.Recognizer()

        print("recognizering.... ")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word=r.recognize_google(audio)
            if "google" in word.lower():
                print("Wake word detected!")
                speak("yes Ayan")
                
                
                #listen for the command
                with sr.Microphone() as source:
                    print("Google activated...")
                    audio=r.listen(source)
                    command=r.recognize_google(audio)

                    processCommand(command)    
        except Exception as e:
            print(f"error {e} ") 