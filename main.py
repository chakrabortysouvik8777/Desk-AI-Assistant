import pyttsx3  #used for speak functionality
import speech_recognition as sr  #used for recognizing voice commands
import webbrowser
import datetime
from plyer import notification #used for desktop notification
import pyautogui #use for desktop commands like screenshot
import pywhatkit as pwk #used for send message on whatsapp , email etc
import wikipedia
import gemini
import imagegemini
import time
import json 
import os #used for file handling
import automation
engine = pyttsx3.init()
#speaking functions
voices = engine.getProperty('voices') 
for voice in voices:
    engine.setProperty('voice', voices[1].id)   
rate = engine.getProperty('rate')   # getting details of current speaking rate
engine.setProperty('rate', 150)
volume = engine.getProperty('volume')   # getting to know current volume level (min=0 and max=1)
engine.setProperty('volume',1.0)   
# engine.say("I will speak this text")
# engine.runAndWait()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    engine.stop()
#Listening function
def command():
    content=" "
    while content == " ":
        # obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            audio = r.listen(source)

        # recognize speech using Google Speech Recognition
        try:
            content=r.recognize_google(audio,language ='en-in')
            print("Google Speech Recognition thinks you said " + content)
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))
    return content

# Functions to save and load conversation history
def savehistory(history):
    with open("history.json", "w") as f:
        json.dump(history, f)

def loadhistory():
    if os.path.exists("history.json"):
        with open("history.json", "r") as f:
            return json.load(f)
    return []


def main_process(): # ami ja command debo sei bujhe reply debe
    
    history = loadhistory()
    while True:
        request=command().lower()
        if "hello" in request:
            speak("You hello how can i help you")
        elif "play music" in request:
            speak("dara bhai time lagbe ")
            webbrowser.open("") #paste your music link here
        elif "say date and time" in request:
            now = datetime.datetime.now()
            dt=now.strftime("%B %d, %Y")
            tm=now.strftime("%H:%M")
            print(dt)
            print(tm)
            speak("Current date is"+ dt) #strftime("%Y-%m-%d") gives date in year-month-day format
            speak("Current time is"+ tm) #strftime("%H:%M") gives time in hour and minute format
        elif "new task " in request:
            task= request.replace("new task","")
            task=task.strip()  #use for trim
            if task != "":
                speak("Adding task : "+ task)
                with open("todo.txt","a") as file:
                    file.write(task+"\n")
        elif "speak task " in request:
              with open("todo.txt","r") as file:
                 speak("Your tasks are "+ file.read())
        elif "show my do" in request:
            with open("todo.txt","r") as file:
                 task=file.read()
            notification.notify(
                title="Your tasks are :",
                message=task,
                app_icon=None,
                timeout=10,
            )
        # elif "screenshot" in request:
        #     img=pyautogui.screenshot()
        #     img.save("screenshot.png")
        #     speak("Screenshot taken")
        elif "open whatsapp" in request:
            webbrowser.open("https://web.whatsapp.com/")
        
        elif "open" in request:
            app_name = request.replace("open", "").strip()
            pyautogui.press('win') # Windows key
            time.sleep(1.5)       
            pyautogui.write(app_name, interval=0.1) 
            time.sleep(1)
            pyautogui.press('enter')
            speak(f"Opening {app_name}")
        elif "wikipedia" in request:
            request = request.replace("search wikipedia", "")
            result= wikipedia.summary(request,sentences=1)
            speak("According to wikipedia"+result)
            print(result)
        elif "google" in request:
            request = request.replace("search google", "")
            webbrowser.open("https://www.google.com/search?q="+request)
            speak("According to gulugulugulugulu"+result)
            print(result)
            ''' elif "send email" in request:
            pwk.send_mail("sender",  password,  "NothinKICHU: subject"," message: AJKER MENU KI | MIMEText", " reciever" )
            speak("Email has been sent done")'''# ekhane email er 2 step verification password dite hobe
        elif "tell me" in request:
            request = request.replace("ai", "")
            print(request)
            response = gemini.user_request(request)
            print(response)
            speak(response)
        elif "generate an image" in request:
            request = request.replace("generate an image", "")
            print(request)
            imagegemini.generate_image_free(request)
            speak("Image has been generated and saved as ai_image.jpg")
        
        elif "best deal" in request:
            request = request.replace("Find a best deal", "")
            print(request)
            results = automation.universal_search(request)
            speak("Search completed. Check the console for best deals found.")
        
        elif "exit" in request or "stop" in request:
            speak("Goodbye! See you later")
            break
        else:
            request = request.replace("ai", "")
            history.append({"role": "user", "parts": [{"text": request}]})
            print(request)
            response = gemini.user_request(history)
            history.append({"role": "model", "parts": [{"text": response}]})
            savehistory(history)
            print(response)
            speak(response)
if __name__ == "__main__":           
    main_process()

