import math
import tkinter as tk
from tkinter import messagebox

class FiguraGeometrica:
   
    def __init__(self):
        self.volumen    = 0.0
        self.superficie = 0.0


class Cilindro(FiguraGeometrica):
    
    def __init__(self, radio, altura):
        super().__init__()         
        self.radio  = radio
        self.altura = altura
        self.volumen    = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return math.pi * self.altura * math.pow(self.radio, 2)

    def calcular_superficie(self):
        return (2 * math.pi * self.radio * self.altura) + (2 * math.pi * math.pow(self.radio, 2))


class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__()
        self.radio      = radio
        self.volumen    = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return 1.333 * math.pi * math.pow(self.radio, 3)

    def calcular_superficie(self):
        return 4 * math.pi * math.pow(self.radio, 2)


class Piramide(FiguraGeometrica):
    
    def __init__(self, base, altura, apotema):
        super().__init__()
        self.base     = base
        self.altura   = altura
        self.apotema  = apotema
        self.volumen    = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return (math.pow(self.base, 2) * self.altura) / 3

    def calcular_superficie(self):
        return math.pow(self.base, 2) + (2 * self.base * self.apotema)


def leer_campos(campos):
   
    valores = []
    for nombre, entry in campos:
        texto = entry.get().strip()
        if texto == "":
            raise ValueError(f"El campo '{nombre}' está vacío.")
        valores.append(float(texto))
    return valores


def ventana_figura(titulo, campos_def, calcular_fn):
    
    win = tk.Toplevel()
    win.title(titulo)
    win.resizable(False, False)

    entradas = []
    for i, nombre in enumerate(campos_def):
        tk.Label(win, text=f"{nombre} (cm):").place(x=20, y=20 + i * 35, width=120, height=23)
        e = tk.Entry(win)
        e.place(x=150, y=20 + i * 35, width=120, height=23)
        entradas.append((nombre, e))

    y_btn = 20 + len(campos_def) * 35
    altura_ventana = y_btn + 130

    win.geometry(f"300x{altura_ventana}")

    lbl_vol = tk.StringVar(value="Volumen (cm³) = ")
    lbl_sup = tk.StringVar(value="Superficie (cm²) = ")
    tk.Label(win, textvariable=lbl_vol,  anchor="w").place(x=20, y=y_btn + 45, width=260, height=23)
    tk.Label(win, textvariable=lbl_sup,  anchor="w").place(x=20, y=y_btn + 75, width=260, height=23)

    def calcular():
        try:
            valores = leer_campos(entradas)
            vol, sup = calcular_fn(*valores)
            lbl_vol.set(f"Volumen (cm³) = {vol:.2f}")
            lbl_sup.set(f"Superficie (cm²) = {sup:.2f}")
        except ValueError as e:
            messagebox.showerror("Error", str(e) or "Ingresa solo números válidos.", parent=win)

    tk.Button(win, text="Calcular", command=calcular).place(x=80, y=y_btn + 10, width=130, height=28)


class VentanaPrincipal:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Figuras Geométricas")
        self.ventana.geometry("360x120")
        self.ventana.resizable(False, False)
        self.__inicio()

    def __inicio(self):
        tk.Label(self.ventana, text="Selecciona una figura:", font=("Arial", 11)).place(x=80, y=15)

        figuras = [
            ("Cilindro",  ["Radio", "Altura"],
             lambda r, h: (Cilindro(r, h).volumen, Cilindro(r, h).superficie)),
            ("Esfera",    ["Radio"],
             lambda r:    (Esfera(r).volumen,    Esfera(r).superficie)),
            ("Pirámide",  ["Base", "Altura", "Apotema"],
             lambda b, h, a: (Piramide(b, h, a).volumen, Piramide(b, h, a).superficie)),
        ]

        for i, (nombre, campos, fn) in enumerate(figuras):
            tk.Button(
                self.ventana, text=nombre,
                command=lambda c=campos, n=nombre, f=fn: ventana_figura(n, c, f)
            ).place(x=20 + i * 115, y=55, width=105, height=35)

    def mostrar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    VentanaPrincipal().mostrar()