import customtkinter as ctk


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("CustomTkinter Logic")
app.geometry("520x360")

l1=ctk.CTkLabel(app, text="Kalkulator i thjeshte", font=ctk.CTkFont(size=18, weight="bold"))
l1.pack(pady=15)

#inputet
ctk.CTkLabel(app, text="Number 1:").pack(anchor="w", padx=20)
in1 = ctk.CTkEntry(app, placeholder_text="Shkruani numrin ketu")
in1.pack(padx=20, pady=6, fill="x")

ctk.CTkLabel(app, text="Number 2:").pack(anchors="w", padx=20)
in2 = ctk.CTkEntry(app, placeholder_text="Shkruani numrin ketu")
in2.pack(padx=20, pady=6, fill="x")

#Rezultati
rezultati = ctk.CTkLabel(app, text="Result: -")
rezultati.pack(pady=10)

#Logjika - Funksionet
def calculate():
    a_text = in1.get().strip()
    b_text = in2.get().strip()

    if a_text == "" or b_text == "":
        rezultati.configure(text="Result: Only numbers allowed")
        return
    
    a = int(a_text)
    b = int(b_text)
    rezultati.configure(text=f"Result:{a + b}")

#Funksioni per te fshire fushat
def clear():
    in1.delete(0, "end")
    in2.delete(0, "end")
    rezultati.configure(text="Result: -")

#Butonat
btn_row = ctk.CTkFrame(app)
btn_row.pack(padx=20, pady=15, fill="x")

ctk.CTkButton(btn_row, text="Calculate", command=calculate).pack(side="left",expand=True, fill="x", padx=5)
ctk.CTkButton(btn_row, text="Clear", command=clear).pack(side="left",expand=True, fill="x", padx=5)

app.mainloop()