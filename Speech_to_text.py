import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import threading
import wikipedia as wk
from wikipedia.exceptions import DisambiguationError, PageError
import pyttsx3 as vo
import webbrowser as wb
import pyautogui
import joblib

model = joblib.load("model.pkl")
vectorizer = joblib.load("vector.pkl")

voice = vo.init()
rate = voice.getProperty('rate')
voice.setProperty('rate', 150)

def predict_intent(command):
    X_input = vectorizer.transform([command])
    return model.predict(X_input)[0]

# Function to handle speech recognition
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        text_area.insert(tk.END, "Listening...\n")
        try:
            audio = recognizer.listen(source)
            text_area.insert(tk.END,"Recognizing...\n")
            text = recognizer.recognize_google(audio)
            text_area.insert(tk.END, f"User said: {text}\n")
        except Exception:
            text_area.insert(tk.END, "Could not understand the audio.\n")
            return "None"
        return text

def startListening():
    text = recognize_speech().lower()
    if text == "none":
        return
    intent = predict_intent(text)

    if intent == 'search_wikipedia':
        text_area.insert(tk.END,"Searching Wikipedia...\n")
        voice.say("Searching Wikipedia...")
        voice.runAndWait()
        try:
            topic = text.replace("wikipedia", "").strip()
            summary = wk.summary(topic, sentences=3)
            text_area.insert(tk.END, f"{summary}\n")
            voice.say("According to Wikipedia")
            voice.say(summary)
            voice.runAndWait()
        except DisambiguationError as e:
            text_area.insert(tk.END,f"More Than One Search, Be Specific\n")
        except Exception:
            voice.say("Sorry, I couldn't find anything on Wikipedia.")
            voice.runAndWait()
    
    elif intent == 'play_music':
        text_area.insert(tk.END,"What music would you like to play?\n")
        voice.say("What music would you like to play?")
        voice.runAndWait()
        song = recognize_speech()
        playmusic(song)
    
    elif intent == 'open_youtube':
        text_area.insert(tk.END,"Opening YouTube\n")
        voice.say("Opening YouTube")
        voice.runAndWait()
        wb.open("https://www.youtube.com")

    elif intent == "hello":
        text_area.insert(tk.END,"Hello, I am your Assistant How may i help you\n")
        voice.say("Hello, I am your Assistant How may i help you")
        voice.runAndWait()

    elif intent == "greetings":
        text_area.insert(tk.END,"I am good, how may i help you.\n")
        voice.say("I am good, how may i help you")
        voice.runAndWait()
    
    elif intent == "morning":
        text_area.insert(tk.END,"Good Morning, how may i help you.\n")
        voice.say("Good Morning, how may i help you")
        voice.runAndWait()
    
    elif intent == "evening":
        text_area.insert(tk.END,"Good evening, how may i help you.\n")
        voice.say("Good evening, how may i help you")
        voice.runAndWait()
    
    elif intent == 'exit':
        text_area.insert(tk.END,"Good Bye Sir.\n")
        voice.say("Goodbye Sir!")
        voice.runAndWait()
        root.quit()

    else:
        text_area.insert(tk.END,f"{text}\n")
        voice.say(text)
        voice.runAndWait()

def playmusic(song_name):
    song = song_name.replace(' ', '+')
    url = f"https://www.youtube.com/results?search_query={song}"
    wb.open(url)
    voice.say(f"Searching {song_name} on YouTube")
    voice.runAndWait()
    pyautogui.press('tab', presses=3)
    pyautogui.press('enter')

# Threaded call to avoid freezing GUI
def start_recording():
    threading.Thread(target=startListening, daemon=True).start()

# Tkinter GUI
root = tk.Tk()
root.title("Speech to Text")
root.configure(bg="#000000")

title = tk.Label(root, text="Speech to text", font=("Helvetica", 16), fg="white", bg="#000000")
title.pack(pady=10)

text_area = scrolledtext.ScrolledText(root, width=70, height=20, font=("Helvetica", 12))
text_area.pack(padx=10, pady=10)

button_frame = tk.Frame(root, bg="#000000")
button_frame.pack(pady=10)

record_button = tk.Button(button_frame, text="Record", fg="red", bg="white",font=("Helvetica", 12), padx=10, pady=5, command=start_recording)
record_button.pack(side="left", padx=10)

exit_button = tk.Button(button_frame, text="Exit", fg="red", bg="white",font=("Helvetica", 12), padx=10, pady=5, command=root.quit)
exit_button.pack(side="left", padx=10)

root.mainloop()