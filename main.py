import tkinter as tk

window = tk.Tk()
window.title("Калькулятор")
window.geometry("300x400")

label = tk.Label(window, text="Здесь будут кнопки", font=("Arial", 14))
label.pack(pady=50)

# --- МЕСТО ДЛЯ ФУНКЦИЙ ---

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

btn_add = tk.Button(window, text="Сложить", command=lambda: print(add(2, 3)))
btn_add.pack()

btn_sub = tk.Button(window, text="Вычесть", command=lambda: print(subtract(5, 2)))
btn_sub.pack()

window.mainloop()