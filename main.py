import tkinter as tk

window = tk.Tk()
window.title("Калькулятор")
window.geometry("300x400")

label = tk.Label(window, text="Здесь будут кнопки", font=("Arial", 14))
label.pack(pady=50)

# --- МЕСТО ДЛЯ ФУНКЦИЙ ---

window.mainloop()