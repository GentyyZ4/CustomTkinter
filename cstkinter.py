import customtkinter as ctk

# Mode and theme 
ctk.set_appearance_mode("Dark") #Mode: "System" (standard), "Dark" "Light"
ctk.set_default_color_theme("green") #green

#Dritarja kryesore
app = ctk.CTk()
app.title("CustomTkinter")
app.geometry("700x620")

#Fonti i shkronjave
title_font = ctk.CTkFont(size=18, weight="bold")

#Frame kryesore/ divi
main = ctk.CTkFrame(app, corner_radius=12)
main.pack(padx=20, pady=20, fill="both", expand=True)

#Label
Label1 = ctk.CTkLabel(main, text="Student Form", font=title_font)
Label1.pack(pady=(10, 15))

#Label & Inputi 
ctk.CTkLabel(main, text="Full Name:").pack(anchor="w", padx=20)
ctk.CTkEntry(main, placeholder_text="Write your name").pack(
    padx=20, pady=6, fill="x"
)

#Label dhe inputi per moshen
ctk.CTkLabel(main,text="Age:").pack(anchor="w", padx=20)
ctk.CTkEntry(main, placeholder_text="Write your age").pack(
    padx=20, pady=6, fill="x"
)

# Dropdown menu
ctk.CTkLabel(main, text="Track:").pack(anchor="w", padx=20)
ctk.CTkOptionMenu(
    main,
    values=["Python", "Pandas", "GUI", "Database"]
).pack(padx=20,pady=6,fill="x")

#Slideri
ctk.CTkLabel(main, text="Level (0-100):").pack(anchor="w",padx=20)
slider = ctk.CTkSlider(main, from_=0, to=100, number_of_steps=99)
slider.set(3)
slider.pack(padx=20, pady=8, fill="x"
)

#Switch
ctk.CTkSwitch(main, text="Enable notifications").pack(
    padx=20, pady=6, anchor="w"
)

#checkboxi
ctk.CTkCheckBox(main,text="Accept terms").pack(
    padx=20, pady=6, anchor="w"
)

#Segmented button- Butona te ngjitur
ctk.CTkLabel(main, text="Gender:").pack(anchor="w",padx=20)
ctk.CTkSegmentedButton(
    main,
    values=["Male", "Female", "Other"]
).pack(padx=20, pady=8, fill="x")

#submit button
ctk.CTkButton(main,text="Submit").pack(
    pady=(15,8)
)

#Status label
ctk.CTkLabel(main, text="Status: Ready").pack(pady=(0, 10))

#Run app
app.mainloop()