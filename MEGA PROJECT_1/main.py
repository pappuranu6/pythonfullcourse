import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")

    elif"pwan singh song" in c.lower():
        webbrowser.open("https://youtu.be/mVqCSCIz0oA?list=RD3Wm1oE3t_HE")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link= musiclibrary.music[song]
        webbrowser.open(link)

if __name__ == "__main__":
    speak("Initializing jarvis...")

    while True:
        print("Recognizing...")

        try:
            # Wake word listening
            with sr.Microphone() as source:
                print("Listening..")
                audio = recognizer.listen(source)

            word = recognizer.recognize_google(audio)
            print("Heard:", word)

            #  Flexible wake word check
            if any(w in word.lower() for w in ["jarvis","jarvs","jarvises"]):
                speak("Yes Boss")

                # Command listening
                with sr.Microphone() as source:
                    print("jarvis Active..")
                    audio = recognizer.listen(source)

                command = recognizer.recognize_google(audio)
                print("Command:", command)
                processCommand(command)

        except sr.UnknownValueError:
            print("Samajh nahi aaya, dobara bolo")

        except sr.RequestError:
            print("Internet problem")

        except Exception as e:
            print("Error:", e)
            