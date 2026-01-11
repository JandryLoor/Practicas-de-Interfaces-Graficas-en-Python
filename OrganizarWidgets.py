import tkinter as tk
from tkinter import Frame, Label, Button

class AplicacionHolaMundo(Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self.crear_widgets()

    def crear_widgets(self):
        self.msg = Label(self, text="Hola Mundo como estas", font=("Verdana", 14))
        self.msg.pack(side="top", pady=10)

        self.btn_salir = Button(self, text="Salir", fg="red", command=self.master.destroy)
        self.btn_salir.pack(side="bottom", pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Ejemplo de Clases")
    root.geometry("200x150")
    app = AplicacionHolaMundo(master=root)
    app.mainloop()
    