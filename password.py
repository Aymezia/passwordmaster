import secrets
import string
import tkinter
from zxcvbn import zxcvbn
import pyperclip
import customtkinter

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")
app = customtkinter.CTk()
app.geometry("400x350")
app.title("Générateur de mot de passe")
alphabet = string.ascii_letters + string.digits + string.punctuation
length_var = tkinter.IntVar(value=12)
copy_var = tkinter.BooleanVar(value=True)

def update_slider_color(score):
    if score <= 1:
        color = "#ff3b30"
    elif score == 2:
        color = "#ff9500"
    elif score == 3:
        color = "#ffd60a"
    else:
        color = "#30d158"
    slider.configure(progress_color=color, button_color=color)
    return color

def animate_label(label, text, delay=50):
    label.configure(text="")
    for i in range(len(text)):
        app.after(delay * i, lambda i=i: label.configure(text=text[:i+1]))

def estimate_strength(length):
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return zxcvbn(password)["score"]

def button_function():
    password_length = length_var.get()
    if password_length < 4:
        label_result.configure(text="Entrez une longueur d'au moins 4 caractères.")
        label_password.configure(text="")
        label_strength.configure(text="")
        return

    password = ''.join(secrets.choice(alphabet) for _ in range(password_length))
    strength = zxcvbn(password)
    score = strength["score"]
    strength_text = "Fort" if score >= 3 else "Faible"

    if copy_var.get():
        pyperclip.copy(password)
        label_result.configure(text="Mot de passe copié dans le presse-papiers.")
    else:
        label_result.configure(text="Mot de passe généré.")

    animate_label(label_password, f"Mot de passe: {password}")
    label_strength.configure(text=f"Force: {strength_text} ({score}/4)")
    update_slider_color(score)

def slider_changed(value):
    length = int(round(float(value)))
    length_var.set(length)
    label_length.configure(text=f"Longueur : {length}")

    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    strength = zxcvbn(password)
    score = strength["score"]
    strength_text = "Fort" if score >= 3 else "Faible"

    if copy_var.get():
        pyperclip.copy(password)
        label_result.configure(text="Mot de passe copié dans le presse-papiers.")
    else:
        label_result.configure(text="Mot de passe généré.")

    animate_label(label_password, f"Mot de passe: {password}")
    label_strength.configure(text=f"Force : {strength_text} ({score}/4)")
    update_slider_color(score)

label_title = customtkinter.CTkLabel(app, text="Générateur de mot de passe", font=("Arial", 20, "bold"))
label_title.pack(pady=(20, 10))

frame = customtkinter.CTkFrame(app, corner_radius=15)
frame.pack(pady=10, padx=20, fill="both", expand=True)

label_length = customtkinter.CTkLabel(frame, text=f"Longueur : {length_var.get()}", font=("Arial", 14))
label_length.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="w")
slider = customtkinter.CTkSlider(frame, from_=4, to=32, number_of_steps=28, command=slider_changed)
slider.set(length_var.get())
slider.grid(row=0, column=1, padx=(5, 10), pady=10, sticky="ew")
frame.grid_columnconfigure(1, weight=1)

checkbox = customtkinter.CTkCheckBox(frame, text="Copier automatiquement", variable=copy_var)
checkbox.grid(row=1, column=0, columnspan=2, pady=(10, 5), padx=10, sticky="w")

button = customtkinter.CTkButton(frame, text="Générer le mot de passe", command=button_function, corner_radius=10)
button.grid(row=2, column=0, columnspan=2, pady=10, padx=10, sticky="ew")

label_password = customtkinter.CTkLabel(frame, text="", wraplength=330, font=("Segoe UI", 12), justify="center")
label_password.grid(row=3, column=0, columnspan=2, padx=10, pady=(10, 5))

label_strength = customtkinter.CTkLabel(frame, text="", font=("Arial", 12))
label_strength.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

label_result = customtkinter.CTkLabel(frame, text="", font=("Arial", 10), text_color="gray")
label_result.grid(row=5, column=0, columnspan=2, padx=10, pady=(5, 15))

app.mainloop()