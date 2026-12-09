import tkinter as tk
from tkinter import messagebox
import math


def div_numeros():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = num1 / num2
        messagebox.showinfo("Resultado", f"el coeficiente es: {resultado}")
    except ValueError:
        messagebox.showerror("Erro", ".Por favor, coloque números válidos")
    except ZeroDivisionError:
        messagebox.showerror("Erro", " Division por zero no es permitida.")

def Mult_num():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = num1 * num2
        messagebox.showinfo("resultado",f"a multiplicacion es: {resultado} ")
    except ValueError:
        messagebox.showerror("error")

def suma_num():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = num1 + num2
        messagebox.showinfo("resultado",f"a suma es: {resultado}")
    except ValueError:
        messagebox.showerror("error")


def resta_num():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = num1 - num2
        messagebox.showinfo("resultado",f"a resta es: {resultado}")
    except ValueError:
        messagebox.showerror("error")
def raiz_num():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = math.sqrt(num1)
        resulrado2= math.sqrt(num2)
        messagebox.showinfo ("resultado",f"a raiz es: {resultado} y {resulrado2}")
    except ValueError:
        messagebox.showerror("error")


janela = tk.Tk()
janela.title("Calculadora ")


label_num1 = tk.Label(janela, text="Numero 1:")
label_num1.grid(row=0, column=0, padx=10, pady=5, sticky="e")

entry_num1 = tk.Entry(janela)
entry_num1.grid(row=0, column=1, padx=10, pady=5)

label_num2 = tk.Label(janela, text="Numero 2:")
label_num2.grid(row=1, column=0, padx=10, pady=5, sticky="e")

entry_num2 = tk.Entry(janela)
entry_num2.grid(row=1, column=1, padx=10, pady=5)

botao_div = tk.Button(janela, text="Dividir", command=div_numeros)
botao_div.grid(row=2, columnspan=2, padx=10, pady=5)
botao_mult = tk.Button(janela, text="Multiplicar", command=Mult_num)
botao_mult.grid(row=2, column=2, padx=10, pady=5)
botao_suma = tk.Button(janela, text="Sumar", command=suma_num)
botao_suma.grid(row=3, column=1, padx=10, pady=5)
botao_resta = tk.Button(janela, text="Restar", command=resta_num)
botao_resta.grid(row=3, column=2, padx=10, pady=5)
botao_raiz = tk.Button(janela, text="Raiz", command=raiz_num)
botao_raiz.grid(row=4, column=1, padx=10, pady=5)
janela.mainloop()

janela.mainloop()