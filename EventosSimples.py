import tkinter as tk

def mostrar_saludo():
    """Toma el texto del input y lo muestra en la consola."""
    nombre = entrada_texto.get()
    if nombre:
        print(f"Hola, {nombre}! Botón presionado.")
        lbl_resultado.config(text=f"Saludos, {nombre}!", fg="blue")
    else:
        print("Por favor, escribe algo.")

root = tk.Tk()
root.title("Mi Primera App en Python")
root.geometry("400x300")

lbl_instruccion = tk.Label(root, text="Escribe tu nombre abajo:", font=("Arial", 12))
lbl_instruccion.pack(pady=10) 

entrada_texto = tk.Entry(root, width=30)
entrada_texto.pack(pady=5)

btn_accion = tk.Button(root, text="Enviar Saludo", command=mostrar_saludo, bg="#dddddd")
btn_accion.pack(pady=10)

lbl_resultado = tk.Label(root, text="")
lbl_resultado.pack(pady=20)

if __name__ == "__main__":
    root.mainloop()