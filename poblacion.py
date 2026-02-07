from tkinter import Button, Tk, Label, Entry, Frame
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

fig, ax = plt.subplots(figsize=(5,4))
canvas = None

# ---------------- FUNCIONES ---------------- #

def ejemplo():
    P0.delete(0,"end")
    r.delete(0,"end")
    K.delete(0,"end")
    tiempo.delete(0,"end")
    P0.insert(0,"50")
    r.insert(0,"0.2")
    K.insert(0,"500")
    tiempo.insert(0,"50")

def limpiar():
    P0.delete(0,"end")
    r.delete(0,"end")
    K.delete(0,"end")
    tiempo.delete(0,"end")

def graficar():
    global ax, canvas
    try:
        var_P0 = float(P0.get())
        var_r = float(r.get())
        var_K = float(K.get())
        var_t = float(tiempo.get())

        # VALIDACIONES
        if var_P0 <= 0 or var_r <= 0 or var_K <= 0 or var_t <= 0:
            resultado.config(text="Todos los valores deben ser positivos")
            return
        if var_P0 > var_K:
            resultado.config(text="P0 no puede ser mayor que K")
            return

        # LIMPIAR GRAFICA
        ax.clear()

        t = np.linspace(0, var_t, 500)
        P = var_K / (1 + ((var_K - var_P0)/var_P0) * np.exp(-var_r * t))

        ax.plot(t, P, linewidth=2, label="Población P(t)")
        ax.axhline(var_K, linestyle="--", label="Capacidad K")
        ax.set_xlabel("Tiempo")
        ax.set_ylabel("Población")
        ax.set_title("Crecimiento Poblacional Logístico")
        ax.legend()
        ax.grid()

        if canvas is None:
            canvas = FigureCanvasTkAgg(fig, master=frame_grafica)
            canvas.get_tk_widget().pack(fill="both", expand=True)

        canvas.draw()

        resultado.config(text=f"Resultado: P0={var_P0}, r={var_r}, K={var_K}, t={var_t}")

    except:
        resultado.config(text="Ingrese valores numéricos válidos")

# ---------------- VENTANA ---------------- #

ventana = Tk()
ventana.geometry("1000x700")
ventana.title("Modelo de Crecimiento Poblacional")

Label(ventana, text="Modelo Logístico de Crecimiento Poblacional", font=("Arial",16)).place(x=20,y=10)

Label(ventana,text="Población inicial (P0)").place(x=20,y=60)
P0 = Entry(ventana,width=10); P0.place(x=200,y=60)

Label(ventana,text="Tasa crecimiento (r)").place(x=20,y=100)
r = Entry(ventana,width=10); r.place(x=200,y=100)

Label(ventana,text="Capacidad máxima (K)").place(x=20,y=140)
K = Entry(ventana,width=10); K.place(x=200,y=140)

Label(ventana,text="Tiempo").place(x=20,y=180)
tiempo = Entry(ventana,width=10); tiempo.place(x=200,y=180)

resultado = Label(ventana,text="",font=("Arial",10))
resultado.place(x=20,y=220)

Button(ventana,text="Graficar",command=graficar).place(x=20,y=260)
Button(ventana,text="Ejemplo",command=ejemplo).place(x=100,y=260)
Button(ventana,text="Limpiar",command=limpiar).place(x=170,y=260)

# Frame gráfica
frame_grafica = Frame(ventana,width=500,height=400,bg="white")
frame_grafica.place(x=400,y=60)

ventana.mainloop()
