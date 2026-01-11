import tkinter as tk
from tkinter import messagebox

def funcion_abrir():
    print("Simulando abrir archivo...")
    lbl_status.config(text="Acción: Abrir Archivo")

def funcion_guardar():
    print("Simulando guardar...")
    lbl_status.config(text="Acción: Guardar Archivo")

def funcion_ayuda():
    messagebox.showinfo("Ayuda", "Este es un ejemplo de menús en Tkinter extraído de Practicas.pdf")

root = tk.Tk()
root.title("Ventana con Menús")
root.geometry("400x200")

barra_menu = tk.Menu(root)

menu_archivo = tk.Menu(barra_menu, tearoff=0) 
menu_archivo.add_command(label="Abrir", command=funcion_abrir)
menu_archivo.add_command(label="Guardar", command=funcion_guardar)
menu_archivo.add_separator()
menu_archivo.add_command(label="Salir", command=root.quit)

menu_ayuda = tk.Menu(barra_menu, tearoff=0)
menu_ayuda.add_command(label="Acerca de", command=funcion_ayuda)

barra_menu.add_cascade(label="Archivo", menu=menu_archivo)
barra_menu.add_cascade(label="Ayuda", menu=menu_ayuda)

root.config(menu=barra_menu)

lbl_status = tk.Label(root, text="Listo", relief=tk.SUNKEN, anchor=tk.W)
lbl_status.pack(side=tk.BOTTOM, fill=tk.X)

root.mainloop()