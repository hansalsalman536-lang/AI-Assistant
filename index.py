import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import pyautogui
import wikipedia
import pywhatkit as pwk
import openai_request as ai
import img_generation

engine = pyttsx3.init('sapi5')
engine.setProperty('voices', 2)
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def command():
    content = " "
    while content == " ":
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("yes i can recognize you")
            audio = r.listen(source)
            #audio=r.listen(source)

        try:
            speak(r.recognize_google(audio, language='en-in'))
            content = (r.recognize_google(audio, language='en-in'))
            print("recognize you")
            print("your command " + content)
        except Exception as e:
            print("please try again")
        return content


def main_process():
    while True:
        request = command().lower()
        song = random.randint(1, 5)
        if "youtube" in request:
            webbrowser.open("https://www.youtube.com")
        elif "kgn" in request:
            webbrowser.open("https://youtu.be/ynEsL38ZYoI?si=rwB9G81xQH2BZLk3")
        elif "dongri sultan" in request:
            webbrowser.open("https://youtu.be/Ft2F_cYmJvc?si=1eJhgzk8m-KTssPF")
        elif "play chameli" in request:
            webbrowser.open("https://www.youtube.com/watch?v=QcQpqWhTBCE&list=RDQcQpqWhTBCE&start_radio=1")

        elif "open" in request:
            query = request.replace("open", "")
            pyautogui.press("super")
            pyautogui.typewrite(query)
            pyautogui.sleep(2)
            pyautogui.press("enter")

        elif "wikipedia" in request:
            request = request.replace("jarvis", "")
            request = request.replace("search wikipedia", "")
            print(request)
            result = wikipedia.summary(request, sentences=2)
            print(result)
            speak(result)

        elif "search google " in request:
            request = request.replace("jarvis", "")
            request = request.replace("search google ", "")
            webbrowser.open("https://www.google.com/search?q=" + request)
            #pyautogui.press("enter")

        elif " send whatsapp " in request:
            pwk.sendwhatmsg("918291112113","hi kaise ho",17,22,30)

        elif"image" in request:
            request=request.replace("jarvis","")
            img_generation.generate_image(request)
            
        elif "ask ai" in request:
            request=request.replace("jarvis","")
            request=request.replace("ask ai","")
            
            print(request)
            response=ai.send_request(request)
            print(response)
            speak(response)
       

        #print(request)
        
main_process()