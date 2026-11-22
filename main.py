import tkinter as tk

window = tk.Tk()
window.title("Калькулятор")
window.geometry("300x400")

label = tk.Label(window, text="Здесь будут кнопки", font=("Arial", 14))
label.pack(pady=50)

# --- МЕСТО ДЛЯ ФУНКЦИЙ ---
def add(a, b):
    return a + b

# ... (код окна)
btn_add = tk.Button(window, text="Сложить", command=lambda: print(add(2, 3)))
btn_add.pack()
window.mainloop()