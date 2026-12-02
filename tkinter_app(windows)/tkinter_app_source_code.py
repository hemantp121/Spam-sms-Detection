from tkinter import Tk, Label, Entry, StringVar, Button, Menu
from tkinter import messagebox as msg
import joblib

import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Load trained model and TF-IDF vectorizer
model = joblib.load(resource_path("spam_sms_detector.pkl"))
tfidf = joblib.load(resource_path("tfidf.pkl"))

t = Tk()
t.title("Spam SMS Detector")
t.minsize(450,140)
t.iconbitmap(resource_path("sms.ico"))

def About():
    msg.showinfo(
    "About",
    "SMS Spam Detector\n\n"
    "Developer: Hemant Pandey\n"
    "GitHub: https://github.com/hemantp121\n"
    "Version: 1.0.0\n\n"
    "Thank you for using our application!"
)
    
mk=Menu(t)
mymenu=Menu(mk,tearoff=0)
mymenu.add_command(label="about",command=About)
mk.add_cascade(label="help",menu=mymenu)
t.config(menu=mk)

l = Label(t, text="Enter SMS message")
l.grid(row=0, column=0, padx=10, pady=10)

var1 = StringVar()

e = Entry(t, width=50, textvariable=var1)
e.grid(row=0, column=1, padx=10, pady=10)

var2 = StringVar()

def submit():
    data = var1.get().strip()

    if not data:
        var2.set("Please enter an SMS message!")
        return

    # Convert SMS into TF-IDF features
    new_sms_tfidf = tfidf.transform([data])

    # Predict
    prediction = model.predict(new_sms_tfidf)

    # Get prediction probability
    probability = model.predict_proba(new_sms_tfidf)

    if prediction[0] == 1:
        result = f"🚨 Result: SPAM\nSpam Probability: {probability[0][1]:.2%}"
    else:
        result = f"✅ Result: HAM (NON SPAM)\nHam Probability: {probability[0][0]:.2%}"

    var2.set(result)

b = Button(t, text="Submit", bg="green", command=submit)
b.grid(row=1, column=1, pady=10)

l = Label(t, textvariable=var2, font=("Arial", 12))
l.grid(row=2, column=0, columnspan=2,pady=10)

t.mainloop()