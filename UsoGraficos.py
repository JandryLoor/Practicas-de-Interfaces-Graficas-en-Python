import tkinter as tk

root = tk.Tk()
root.title("Lienzo de Dibujo")

lienzo = tk.Canvas(root, width=400, height=300, bg="white")
lienzo.pack()
lienzo.create_oval(50, 50, 250, 250, fill="lightblue", outline="blue", width=2)
lienzo.create_line(50, 50, 250, 250, fill="red", width=3)
lienzo.create_line(250, 50, 50, 250, fill="red", width=3)
lienzo.create_arc(300, 50, 380, 130, start=0, extent=150, fill="orange", outline="black")
lienzo.create_text(200, 280, text="Gráficos con Tkinter", font=("Arial", 16, "bold"), fill="gray")

btn_reset = tk.Button(root, text="Salir", command=root.quit)
lienzo.create_window(350, 280, window=btn_reset)

root.mainloop()