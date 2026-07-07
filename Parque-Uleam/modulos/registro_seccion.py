import sqlite3
import tkinter as tk
from tkinter import messagebox
# Importamos la función de inserción que ya habías creado en database
from database import insertar_guardia 


def titulo_parqueadero_uleam(ventana):
    try:
        logo_uleam = tk.PhotoImage(file="assets/logo_uleam.png")
    except Exception:
        # Evita que el programa se caiga si no encuentra la imagen del logo
        logo_uleam = None

    parqueadero_lbl = tk.Label(
        ventana,
        image=logo_uleam,
        text=" PARQUEADERO ULEAM", 
        bg="red3", 
        fg="white", 
        font=("Times New Roman", 24), 
        pady=10,
        compound="left"
    )
    if logo_uleam:
        parqueadero_lbl.image = logo_uleam
    parqueadero_lbl.pack(pady=(0, 20), fill="x")


def registrar_guardia(ventana):
    for borra in ventana.winfo_children():
        borra.destroy()

    titulo_parqueadero_uleam(ventana)

    # CORREGIDO: Se cambia bg="gray13" y fg="white" para armonizar con el fondo oscuro principal
    tk.Label(
        ventana, 
        text="Registrar Guardia", 
        bg="gray13", 
        fg="white", 
        font=("Times New Roman", 18)
    ).pack(pady=(0, 10))

    tk.Label(ventana, text="Usuario", bg="gray13", fg="white", font=("Times New Roman", 12)).pack(pady=(5, 2))
    ingreso_usuario = tk.Entry(ventana, font=("Times New Roman", 12), width=25)
    ingreso_usuario.pack()

    tk.Label(ventana, text="Contraseña", bg="gray13", fg="white", font=("Times New Roman", 12)).pack(pady=(5, 2))
    ingreso_contrasena = tk.Entry(ventana, font=("Times New Roman", 12), width=25, show="*")
    ingreso_contrasena.pack()
    
    contenedor_botones = tk.Frame(ventana, bg="gray13")
    contenedor_botones.pack(pady=15)
    
    tk.Button(
        contenedor_botones,
        text="Registrar",
        font=("Times New Roman", 12),
        bg="snow",
        fg="black",
        command=lambda: registro(ingreso_contrasena, ingreso_usuario, ventana),
        cursor="hand2"
    ).pack(side="left", padx=5)

    # Importación local para el botón Volver
    from modulos.inicio_seccion import login 
    tk.Button(
        ventana, 
        text="Volver",
        font=("Times New Roman", 12), 
        bg="forestgreen", 
        fg="white", 
        command=lambda: login(ventana), 
        cursor="hand2"
    ).pack(pady=10)


def registro(ingreso_contrasena, ingreso_usuario, ventana):
    user = ingreso_usuario.get().strip() # .strip() remueve espacios accidentales al inicio/final
    clave = ingreso_contrasena.get().strip()
    
    if not user or not clave:
        messagebox.showwarning("Advertencia", "Por favor llene todos los campos")
        return

    exito = insertar_guardia(user, clave)
    if exito:
        messagebox.showinfo("Éxito", "Guardia registrado correctamente")
        # CORREGIDO: Importación local aquí para solucionar el NameError y redirigir al login
        from modulos.inicio_seccion import login
        login(ventana)
    else:
        messagebox.showerror("Error", "El usuario ya existe en el sistema")
