import tkinter as tk

def click_boton(valor):
    """Maneja los clics en los botones numéricos y operadores."""
    actual = pantalla.get()
    pantalla.delete(0, tk.END)
    pantalla.insert(0, actual + str(valor))

def calcular():
    """Evalúa la operación matemática."""
    try:
        resultado = eval(pantalla.get())
        pantalla.delete(0, tk.END)
        pantalla.insert(0, str(resultado))
    except Exception as e:
        pantalla.delete(0, tk.END)
        pantalla.insert(0, "Error")

def limpiar():
    """Borra el contenido de la pantalla."""
    pantalla.delete(0, tk.END)

app = tk.Tk()
app.title("Calculadora Básica")
app.geometry("300x400")

pantalla = tk.Entry(app, font=("Arial", 20), width=16, borderwidth=5, justify='right')
pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

botones = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for (texto, fila, col) in botones:
    if texto == '=':
        btn = tk.Button(app, text=texto, padx=20, pady=20, font=("Arial", 14), 
                        command=calcular, bg="#90ee90")
    elif texto == 'C':
        btn = tk.Button(app, text=texto, padx=20, pady=20, font=("Arial", 14), 
                        command=limpiar, bg="#ffcccb")
    else:
        btn = tk.Button(app, text=texto, padx=20, pady=20, font=("Arial", 14), 
                        command=lambda t=texto: click_boton(t))
    
    btn.grid(row=fila, column=col, sticky="nsew")

for i in range(5):
    app.grid_rowconfigure(i, weight=1)
for i in range(4):
    app.grid_columnconfigure(i, weight=1)

if __name__ == "__main__":
    app.mainloop()