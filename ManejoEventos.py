import tkinter as tk

def al_clicar(evento):
    """Callback para clic del mouse."""
    texto = f"Clic en posición: X={evento.x}, Y={evento.y}"
    lbl_info.config(text=texto, bg="yellow")
    lbl_info.focus_set()

def al_teclear(evento):
    """Callback para presión de teclas."""
    texto = f"Tecla: {evento.char}\nCódigo: {evento.keycode}\nSimbolo: {evento.keysym}"
    lbl_info.config(text=texto, bg="lightgreen")

root = tk.Tk()
root.title("Detector de Eventos")
root.geometry("300x300")

instrucciones = tk.Label(root, text="Haz clic o presiona teclas aquí dentro")
instrucciones.pack()

lbl_info = tk.Label(root, text="Esperando acción...", font=("Consolas", 12), relief="groove", borderwidth=2)
lbl_info.pack(expand=True, fill="both", padx=20, pady=20)
lbl_info.bind("<Button-1>", al_clicar)
lbl_info.bind("<Key>", al_teclear)

root.mainloop()