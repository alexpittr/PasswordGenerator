import customtkinter as ctk
import random


ctk.set_appearance_mode("light")     # "dark","light","system"
ctk.set_default_color_theme("green")  # "blue","green",""dark-blue"

app = ctk.CTk()

app.title("")
app.geometry("475x550")

ctk.set_appearance_mode("dark")

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()"


levels = {"Low": lower, "Medium": lower + upper, "Strong": lower + upper + digits + symbols}


ALPHABET = levels["Strong"]
KEY = 7

def generate():

    chars = levels[seg.get()]
    password = ""
    for i in range(int(sl_len.get())):
        password += random.choice(chars)
    ent_pass.delete(0, "end")
    ent_pass.insert(0, password)

def show_length(value):
    lbl_len.configure(text=f"Μήκος: {int(value)}")




def ceasar(text,shift):
    result= ""
    for c in text:
        result += ALPHABET[(ALPHABET.index(c) + shift) % len(ALPHABET)]

    return result




def encrypt():
    ent_enc.delete(0, "end")
    ent_enc.insert(0, ceasar(ent_pass.get(), KEY))


def decrypt():
    ent_pass.delete(0, "end")
    ent_pass.insert(0, ceasar(ent_enc.get(), -KEY))


def copy():
    app.clipboard_clear()
    app.clipboard_append(ent_pass.get())
    btn_copy.configure(text="COPIED ☑")
    btn_copy.after(1000, lambda: btn_copy.configure(text="📋 Copy"))

def clear():
    ent_pass.delete(0, "end")
    ent_enc.delete(0, "end")

def show():
    ent_pass.configure( show= sw_show.get())


ctk.CTkLabel(app, text="🔐 Password Generator", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=3, pady=15)

ctk.CTkLabel(app, text="Δυσκολία:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
seg = ctk.CTkSegmentedButton(app, values=list(levels))
seg.set("Medium")
seg.grid(row=1, column=1, padx=10, pady=8, sticky="w")


lbl_len = ctk.CTkLabel(app, text="Μήκος: 8", font=("Arial", 15))
lbl_len.grid(row=4, column=0, padx=10, pady=8, sticky="e")
sl_len = ctk.CTkSlider(app, from_=6, to=20, number_of_steps=14, width=170, command=show_length)
sl_len.set(8)
sl_len.grid(row=4, column=1, padx=10, pady=8, sticky="w")

btn_gen = ctk.CTkButton(app, text="🎲 Generate", command=generate, width=320, height=40,
                        corner_radius=20, font=("Arial", 16, "bold"))
btn_gen.grid(row=5, column=0, columnspan=2, pady=8)


ent_pass = ctk.CTkEntry(app, width=320, height=44, font=("Consolas", 18), justify="center",
                        placeholder_text="το password σου")
ent_pass.grid(row=6, column=0, columnspan=2, pady=(15, 5))

btn_copy = ctk.CTkButton(app, text="📋 Copy", command=copy, width=150, height=34, corner_radius=17)
btn_copy.grid(row=7, column=0, padx=5, pady=8, sticky="e")
ctk.CTkButton(app, text="🔒 Encrypt ↓", command=encrypt, width=150, height=34,
              corner_radius=17).grid(row=7, column=1, padx=5, pady=8, sticky="w")

btn_clear = ctk.CTkButton(app, text="🧹Clear", command=clear,width=150, height=34,corner_radius=17)
btn_clear.grid(row=9, column=1, padx=5, pady=8, sticky="w")
ctk.CTkButton(app, text="🔓 Decrypt ↑", command=decrypt, width=150, height=34,
              corner_radius=17).grid(row=9, column=0, padx=5, pady=8, sticky="e")

ent_enc = ctk.CTkEntry(app, width=320, height=44, font=("Consolas", 18), justify="center",
                       text_color="green", placeholder_text="")
ent_enc.grid(row=8, column=0, columnspan=2, pady=5)

sw_show = ctk.CTkSwitch(app, text="👁 Εμφάνιση", onvalue="", offvalue="*", command=show)
sw_show.select()
sw_show.grid(row=6, column=2, padx=10, pady=8, sticky="w")

def theme():

    ctk.set_appearance_mode(themebutton.get())



themebutton = ctk.CTkSwitch(app,text="🌙   /   ☀",onvalue="light",offvalue="dark", command=theme, border_width=2, height=20,width=40)
themebutton.place(x=375,y=18)




app.mainloop()