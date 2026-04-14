import tkinter as tk
from tkinter import ttk
from pyswip import Prolog
from PIL import Image, ImageTk, ImageEnhance

# Initialize Prolog
prolog = Prolog()
prolog.consult("familytree.pl")

# Load & Fade Background

def load_background(path):
    image = Image.open(path)
    image = image.resize((800, 500))

    enhancer = ImageEnhance.Brightness(image)
    image = enhancer.enhance(0.4)

    return ImageTk.PhotoImage(image)


# Logic of the program
def parse_question(question):
    question = question.lower().strip().replace("?", "")
    words = question.split()

    if len(words) < 3:
        return None, None, None, None

    english_map = {
        "father": "father_of",
        "mother": "mother_of",
        "sister": "sister_of",
        "brother": "brother_of",
        "siblings": ["sister_of", "brother_of"]
    }

    sesotho_map = {
        "ntate": "father_of",
        "mme": "mother_of",
        "abuti": "brother_of",
        "ausi": "sister_of"
    }

    if words[0] == "who" and "of" in words:
        relationship = words[3]
        person = words[-1]
        if relationship in english_map:
            return english_map[relationship], relationship, person, "english"

    if words[0] in sesotho_map and ("wa" in words or "oa" in words):
        relationship = words[0]
        person = words[2]
        return sesotho_map[relationship], relationship, person, "sesotho"

    return None, None, None, None


def person_exists(name):
    return bool(list(prolog.query(f"male({name})")) or
                list(prolog.query(f"female({name})")))


def generate_response(results, relationship, person, language):
    if not results:
        if language == "sesotho":
            return f"Ha ho {relationship} ya fumanehang bakeng sa {person.capitalize()}."
        return f"No {relationship} found for {person.capitalize()}."

    names = list(set([r["X"].capitalize() for r in results]))

    if language == "sesotho":
        if len(names) == 1:
            return f"{names[0]} ke {relationship} wa {person.capitalize()}."
        else:
            return f"{', '.join(names)} ke {relationship} ba {person.capitalize()}."
    else:
        if len(names) == 1:
            return f"{names[0]} is {person.capitalize()}'s {relationship}."
        else:
            return f"{', '.join(names)} are {person.capitalize()}'s {relationship}."


def process_question(user_input):
    predicate, relationship, person, language = parse_question(user_input)

    if not predicate:
        return "Sorry, I did not understand the question."

    if not person_exists(person):
        return f"{person.capitalize()} not found."

    results = []

    if isinstance(predicate, list):
        for pred in predicate:
            results.extend(list(prolog.query(f"{pred}(X, {person})")))
    else:
        results = list(prolog.query(f"{predicate}(X, {person})"))

    return generate_response(results, relationship, person, language)

# GUI Setup
window = tk.Tk()
window.title("Kinship AI System")
window.geometry("800x500")

language_var = tk.StringVar(value="english")

bg_english = load_background("familytree.png")
bg_sesotho = load_background("mosotho.png")

background_label = tk.Label(window)
background_label.place(x=0, y=0, relwidth=1, relheight=1)


# Placeholder Handling to demonstrate examples of questions that can be asked

def set_placeholder(language):
    entry.delete(0, tk.END)
    if language == "english":
        entry.insert(0, "Who is the mother of Jess?")
    else:
        entry.insert(0, "Mme oa jess ke mang?")
    entry.config(fg="gray")


def clear_placeholder(event):
    if entry.get() in ["eg: Who is the mother of Jess?", "Mohlala: Mme oa jess ke mang?"]:
        entry.delete(0, tk.END)
        entry.config(fg="black")


def add_placeholder(event):
    if entry.get() == "":
        set_placeholder(language_var.get())



# Language Toggle between Sesotho and English

def update_language():
    lang = language_var.get()

    # Clear previous output
    output_label.config(text="")

    if lang == "english":
        title_label.config(text="AI Kinship System")
        ask_button.config(text="Ask")
        question_label.config(text="Ask your question:")
        background_label.config(image=bg_english)
        background_label.image = bg_english
    else:
        title_label.config(text="Lenaneo la Lipotso tsa Lelapa")
        ask_button.config(text="Botsa")
        question_label.config(text="Kenya potso ya hao:")
        background_label.config(image=bg_sesotho)
        background_label.image = bg_sesotho

    set_placeholder(lang)


def ask_question():
    user_input = entry.get()

    # Prevent placeholder being processed
    if user_input in ["Who is the mother of Jess?", "Mme oa jess ke mang?"]:
        return

    response = process_question(user_input)
    output_label.config(text=response)

# Styling added to the interface

title_label = tk.Label(window, text="AI Kinship System",
                       font=("Arial", 22, "bold"),
                       bg="#ffffff")
title_label.pack(pady=10)

toggle_frame = tk.Frame(window, bg="#ffffff")
toggle_frame.pack()

tk.Radiobutton(toggle_frame, text="English",
               variable=language_var,
               value="english",
               command=update_language).pack(side="left", padx=10)

tk.Radiobutton(toggle_frame, text="Sesotho",
               variable=language_var,
               value="sesotho",
               command=update_language).pack(side="left", padx=10)

question_label = tk.Label(window,
                          text="Ask your question:",
                          font=("Arial", 12),
                          bg="#ffffff")
question_label.pack(pady=10)

entry = tk.Entry(window, width=60, font=("Arial", 12))
entry.pack(pady=5)

entry.bind("<FocusIn>", clear_placeholder)
entry.bind("<FocusOut>", add_placeholder)

ask_button = tk.Button(window,
                       text="Ask",
                       font=("Arial", 12, "bold"),
                       command=ask_question)
ask_button.pack(pady=10)

output_label = tk.Label(window,
                        text="",
                        wraplength=700,
                        font=("Arial", 12),
                        bg="#ffffff")
output_label.pack(pady=20)

update_language()

window.mainloop()