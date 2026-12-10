import speech_recognition as sr
import tkinter as tk,messagebox
from tkinter import scrolledtext

# Function to recognize speech and add it to the diary
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        text_to_diary.insert(tk.END, "Listening...\n")
        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
            text_to_diary.insert(tk.END, f"{text}\n")
        except sr.UnknownValueError:
            text_to_diary.insert(tk.END, "Sorry, I did not understand that.\n")

# GUI setup
window = tk.Tk()
window.title("Voice-Controlled Diary")

# Scrolled Text widget for the diary
text_to_diary = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=40, height=10)
text_to_diary.pack(padx=10, pady=10)

# Button to start voice recording
record_button = tk.Button(window, text="Record Entry", command=recognize_speech)
record_button.pack(pady=10)


# Add buttons for actions
def add_entry():
    messagebox.showinfo("Add Entry", "This will open a new window to add a diary entry.")

def set_reminder():
    messagebox.showinfo("Set Reminder", "This will open a new window to set a reminder.")

def voice_note():
    messagebox.showinfo("Voice Note", "This will open a new window to record a voice note.")

window = tk.Tk()
window.title("Diary App")

add_entry_button = tk.Button(window, text="Add Entry", command=add_entry)
add_entry_button.pack(pady=10)
voice_note_button = tk.Button(window, text="Voice Note", command=voice_note)
voice_note_button.pack(pady=10)
reminder_button = tk.Button(window, text="Set Reminder", command=set_reminder)
reminder_button.pack(pady=10)

# Calendar
calendar = tk.Label(window, text="Calendar goes here")
calendar.pack(pady=10)


window.mainloop()
# This code creates a simple voice-controlled diary application using Tkinter and SpeechRecognition.
# It allows users to record their voice entries, which are then transcribed and displayed in a scrolled text widget.
# The GUI includes a button to start recording and a scrolled text area to display the diary entries.
# The application can be extended with additional features like adding entries, voice notes, reminders, and a calendar.
# The diary entries are displayed in a scrollable text area, making it easy to review past entries.
# The application is designed to be user-friendly, with a simple interface and clear instructions for use.
# The diary can be further enhanced with features like saving entries to a file, searching through entries, or integrating with a calendar API for reminders.
# The application is a great starting point for building a more comprehensive voice-controlled diary system.    