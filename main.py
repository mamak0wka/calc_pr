import tkinter as tk
import math
def start_app():
    window = tk.Tk()
    window.title("Калькулятор")
    window.geometry("300x400")

    label = tk.Label(window, text="Калькулятор", font=("Arial", 14))
    label.pack(pady=50)

    # --- МЕСТО ДЛЯ ФУНКЦИЙ ---
    def add(a, b):
        return a + b

    def subtract(a, b):
        return a - b

    def my_sin(x):
        return math.sin(x)

    def my_sqrt(x):
        return math.sqrt(x)


    btn_add = tk.Button(window, text="Сложить", command=lambda: print(add(2, 3)))
    btn_add.pack()

    btn_sub = tk.Button(window, text="Вычесть", command=lambda: print(subtract(5, 2)))
    btn_sub.pack()

    btn_sin = tk.Button(window, text="Синус", command=lambda: print(my_sin(0)))
    btn_sin.pack()

    btn_sqrt = tk.Button(window, text="Корень", command=lambda: print(my_sqrt(9)))
    btn_sqrt.pack()

    window.mainloop()
if __name__ == "__main__":
    start_app()