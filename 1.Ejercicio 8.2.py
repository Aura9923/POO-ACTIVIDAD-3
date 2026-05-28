import math
import tkinter as tk
from tkinter import messagebox
 
 
class Notas:
    def __init__(self):
        self.lista_notas = [0.0] * 5
 
    def calcular_promedio(self):
        return sum(self.lista_notas) / len(self.lista_notas)
 
    def calcular_desviacion(self):
        prom = self.calcular_promedio()
        suma = sum(math.pow(n - prom, 2) for n in self.lista_notas)
        return math.sqrt(suma / len(self.lista_notas))
 
    def calcular_mayor(self):
        return max(self.lista_notas)
 
    def calcular_menor(self):
        return min(self.lista_notas)
 
 
class VentanaPrincipal:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Notas")
        self.ventana.geometry("320x400")
        self.ventana.resizable(False, False)
        self.campos = []
        self.texto_promedio   = tk.StringVar(value="Promedio = ")
        self.texto_desviacion = tk.StringVar(value="Desviación estándar = ")
        self.texto_mayor      = tk.StringVar(value="Nota mayor = ")
        self.texto_menor      = tk.StringVar(value="Nota menor = ")
        self.__inicio()
 
    def __inicio(self):
        for i in range(5):
            tk.Label(self.ventana, text=f"Nota {i + 1}:").place(x=20, y=20 + i * 35, width=80, height=23)
            campo = tk.Entry(self.ventana)
            campo.place(x=110, y=20 + i * 35, width=135, height=23)
            self.campos.append(campo)
 
        tk.Button(self.ventana, text="Calcular", command=self.__calcular).place(x=20, y=200, width=100, height=30)
        tk.Button(self.ventana, text="Limpiar",  command=self.__limpiar).place(x=130, y=200, width=100, height=30)
 
        tk.Frame(self.ventana, height=2, bg="gray").place(x=10, y=243, width=300)
 
        for texto, y in [(self.texto_promedio, 255), (self.texto_desviacion, 285),
                         (self.texto_mayor, 315), (self.texto_menor, 345)]:
            tk.Label(self.ventana, textvariable=texto, anchor="w").place(x=20, y=y, width=280, height=25)
 
    def __calcular(self):
        notas = Notas()
        for i, campo in enumerate(self.campos):
            texto = campo.get().strip()
            if texto == "":
                messagebox.showwarning("Campo vacío", f"Debes ingresar la Nota {i + 1}.")
                return
            try:
                notas.lista_notas[i] = float(texto)
            except ValueError:
                messagebox.showerror("Dato inválido", f"La Nota {i + 1} no es un número válido.")
                return
 
        self.texto_promedio.set(f"Promedio = {notas.calcular_promedio():.2f}")
        self.texto_desviacion.set(f"Desviación estándar = {notas.calcular_desviacion():.2f}")
        self.texto_mayor.set(f"Nota mayor = {notas.calcular_mayor()}")
        self.texto_menor.set(f"Nota menor = {notas.calcular_menor()}")
 
    def __limpiar(self):
        for campo in self.campos:
            campo.delete(0, tk.END)
        self.texto_promedio.set("Promedio = ")
        self.texto_desviacion.set("Desviación estándar = ")
        self.texto_mayor.set("Nota mayor = ")
        self.texto_menor.set("Nota menor = ")
 
    def mostrar(self):
        self.ventana.mainloop()
 
 
class Principal:
    @staticmethod
    def main():
        VentanaPrincipal().mostrar()
 
 
if __name__ == "__main__":
    Principal.main()