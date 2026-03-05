import tkinter as tk
from pymongo import MongoClient

def fnBoton():
    nombre = txtImput1.get()

    txtResultado.delete("1.0", tk.END)

    resultado = alumnos.find({"nombre": nombre})

    encontrado = False

    for documento in resultado:
        encontrado = True
        txtResultado.insert(tk.END,
            f"ID: {documento['_id']}\n"
            f"Nombre: {documento['nombre']}\n"
            f"Apellido: {documento['apellido']}\n"
            f"Teléfono: {documento['telefono']}\n"
            "----------------------\n"
        )

    if not encontrado:
        txtResultado.insert(tk.END, "No se encontraron resultados.")

#-------CONEXION A LA BASE DE DATOS----------
cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["mydb"]
alumnos = db["alumnos"]

#-------INTERFAZ----------

ventana = tk.Tk()

ventana.title("Interfaz de Usuario")
ventana.geometry("350x270")
 
lbtitulo = tk.Label(ventana, text="Sistema de Alumnos", font=("Arial",24))
lbtitulo.place(x=0, y=0)

lb1 = tk.Label(ventana, text="Nombre a buscar: ")
lb1.place(x=0, y=50)

txtImput1 = tk.Entry(ventana)
txtImput1.place(x=100, y=52)

txtResultado = tk.Text(ventana, width=40, height=10)
txtResultado.place(x=10, y=90)

btAceptar = tk.Button(ventana, text="Buscar", command=fnBoton)
btAceptar.place(x=235, y=47)

btSalir = tk.Button(ventana, text="Salir", command=ventana.quit)
btSalir.place(x=290, y=47)

ventana.mainloop()

