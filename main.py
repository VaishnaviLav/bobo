import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
def processCommand(c):
    print(c)
    pass

if __name__ == "__main__":
    speak("Initializing bobo...")

    while True:
        with sr.Microphone() as source:
            print("Recognizing...")
            try:
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

                word = recognizer.recognize_google(audio)
                if (word.lower() == "bobo"):
                    speak("Yaa")
                    # listen for command
                    with sr.Microphone() as source:
                        print("bobo Active...")
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                        command = recognizer.recognize_google(audio)

                        processCommand(command)

            except sr.WaitTimeoutError:
                print("Listening timed out while waiting for phrase to start")
            except Exception as e:
                print("Error {0}".format(e))