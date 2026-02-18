import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Scientific Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        # Поле ввода/вывода
        input_frame = tk.Frame(self.root, width=400, height=100, bd=0, highlightbackground="black", highlightthickness=1)
        input_frame.pack(side=tk.TOP)

        input_field = tk.Entry(input_frame, font=('Arial', 24, 'bold'), textvariable=self.input_text, 
                               width=25, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=20)

        # Фрейм для кнопок
        btns_frame = tk.Frame(self.root, width=400, height=500, bg="grey")
        btns_frame.pack()

        # Список кнопок (Текст, Ряд, Колонка)
        buttons = [
            ('C', 1, 0), ('DEL', 1, 1), ('(', 1, 2), (')', 1, 3),
            ('sin', 2, 0), ('cos', 2, 1), ('tan', 2, 2), ('^', 2, 3),
            ('sqrt', 3, 0), ('log', 3, 1), ('pi', 3, 2), ('/', 3, 3),
            ('7', 4, 0), ('8', 4, 1), ('9', 4, 2), ('*', 4, 3),
            ('4', 5, 0), ('5', 5, 1), ('6', 5, 2), ('-', 5, 3),
            ('1', 6, 0), ('2', 6, 1), ('3', 6, 2), ('+', 6, 3),
            ('0', 7, 0), ('.', 7, 1), ('exp', 7, 2), ('=', 7, 3)
        ]

        for (text, row, col) in buttons:
            self.create_button(text, row, col, btns_frame)

    def create_button(self, text, row, col, frame):
        # Настройка цвета для функциональных кнопок
        bg_color = "#fff"
        if text in ['=', '+', '-', '*', '/', '^', 'C', 'DEL']:
            bg_color = "#f9a825"
        elif text in ['sin', 'cos', 'tan', 'sqrt', 'log', 'pi', 'exp']:
            bg_color = "#b3e5fc"

        button = tk.Button(frame, text=text, width=10, height=3, fg="black", bg=bg_color, cursor="hand2",
                           command=lambda: self.on_click(text))
        button.grid(row=row, column=col, padx=1, pady=1, sticky="nsew")

    def on_click(self, char):
        if char == "C":
            self.expression = ""
        elif char == "DEL":
            self.expression = self.expression[:-1]
        elif char == "=":
            try:
                # Заменяем символы для корректной работы eval
                temp_expr = self.expression.replace('^', '**')
                temp_expr = temp_expr.replace('pi', str(math.pi))
                temp_expr = temp_expr.replace('exp', str(math.e))
                
                # Обработка функций через math
                if 'sin' in temp_expr: temp_expr = temp_expr.replace('sin', 'math.sin(math.radians') + ')'
                if 'cos' in temp_expr: temp_expr = temp_expr.replace('cos', 'math.cos(math.radians') + ')'
                if 'tan' in temp_expr: temp_expr = temp_expr.replace('tan', 'math.tan(math.radians') + ')'
                if 'sqrt' in temp_expr: temp_expr = temp_expr.replace('sqrt', 'math.sqrt')
                if 'log' in temp_expr: temp_expr = temp_expr.replace('log', 'math.log10')

                self.expression = str(eval(temp_expr))
            except Exception as e:
                messagebox.showerror("Ошибка", "Некорректное выражение")
                self.expression = ""
        else:
            # Для функций добавляем скобку автоматически
            if char in ['sin', 'cos', 'tan', 'sqrt', 'log']:
                self.expression += char + "("
            else:
                self.expression += str(char)

        self.input_text.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()