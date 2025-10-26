import tkinter as tk
from tkinter import ttk

def abrir_catalogo():
    for widget in root.winfo_children():
        widget.destroy()
    cat = tk.Frame(root, bg="#fdfcfb")
    cat.pack(fill="both", expand=True)
    tk.Label(cat, text="Catálogo", font=("Arial", 24), bg="#fdfcfb", fg="#3e3e3e").pack(pady=10)
    tk.Label(cat, text="Blazer Azul - $150.990 COP", font=("Arial", 16), bg="#fdfcfb", fg="#3e3e3e").pack()
    tk.Label(cat, text="Jeans Negro - $79.990 COP", font=("Arial", 16), bg="#fdfcfb", fg="#3e3e3e").pack()
    tk.Button(cat, text="Ver Mi Armario", command=abrir_armario, bg="#d4c4b0", fg="white", font=("Arial", 14)).pack(pady=20)

def abrir_armario():
    for widget in root.winfo_children():
        widget.destroy()
    arm = tk.Frame(root, bg="#fdfcfb")
    arm.pack(fill="both", expand=True)
    tk.Label(arm, text="Mi Armario", font=("Arial", 24), bg="#fdfcfb", fg="#3e3e3e").pack(pady=10)
    tk.Label(arm, text="Blazer Azul - $150.990 COP", font=("Arial", 16), bg="#fdfcfb", fg="#3e3e3e").pack()
    tk.Label(arm, text="Jeans Negro - $79.990 COP", font=("Arial", 16), bg="#fdfcfb", fg="#3e3e3e").pack()
    tk.Button(arm, text="Volver", command=abrir_catalogo, bg="#d4c4b0", fg="white", font=("Arial", 14)).pack(pady=20)

root = tk.Tk()
root.title("Closet VR")
root.geometry("360x640")
root.configure(bg="#fdfcfb")
abrir_catalogo()
root.mainloop()