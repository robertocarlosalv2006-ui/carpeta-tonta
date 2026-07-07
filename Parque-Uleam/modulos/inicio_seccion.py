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
        font=("Times New Roman", 24),  # Reducido de 60 para que quepa en la pantalla
        pady=10,
        compound="left"
    )
    if logo_uleam:
        parqueadero_lbl.image = logo_uleam
    parqueadero_lbl.pack(pady=(0, 20), fill="x")


def login_guardia(ventana):
    for borra in ventana.winfo_children():
        borra.destroy()

    titulo_parqueadero_uleam(ventana)
    
    btn_login = tk.Button(
        ventana, 
        text="LOGIN GUARDIA",
        font=("Times New Roman", 18), 
        bg="forestgreen", 
        fg="white",
        command=lambda: login(ventana), 
        padx=10,
        cursor="hand2"
    )
    btn_login.pack(pady=40)


def login(ventana):
    for borra in ventana.winfo_children():
        borra.destroy()

    titulo_parqueadero_uleam(ventana)

    # CORREGIDO: Se cambió fg="white" y bg="gray13" para que sea perfectamente legible
    tk.Label(
        ventana, 
        text="Iniciar Sesión - Guardia",  
        bg="gray13",
        fg="white", 
        font=("Times New Roman", 18), 
        width=30
    ).pack(pady=(0, 10))

    tk.Label(ventana, text="Usuario", bg="gray13", fg="white", font=("Times New Roman", 12)).pack(pady=(5, 2))
    ingreso_usuario = tk.Entry(ventana, font=("Times New Roman", 12), width=25)
    ingreso_usuario.pack()

    tk.Label(ventana, text="Contraseña", bg="gray13", fg="white", font=("Times New Roman", 12)).pack(pady=(5, 2))
    ingreso_contrasena = tk.Entry(ventana, font=("Times New Roman", 12), width=25, show="*")
    ingreso_contrasena.pack()
    
    contenedor_botones = tk.Frame(ventana, bg="gray13")
    contenedor_botones.pack(pady=15)
    
    # CORREGIDO: La lógica de validación se importa de forma local al hacer clic
    def ejecutar_validacion():
        from modulos.guardia import validar_usuario_contrasena
        validar_usuario_contrasena(ingreso_usuario, ingreso_contrasena, ventana)

    tk.Button(
        contenedor_botones,
        text="Iniciar Sesión",
        font=("Times New Roman", 12),
        bg="snow",
        fg="black",
        command=ejecutar_validacion,
        cursor="hand2"
    ).pack(side="left", padx=5)

    # CORREGIDO: El registro se importa localmente aquí para romper el bucle circular infinito
    def ir_a_registro():
        from modulos.registro_seccion import registrar_guardia
        registrar_guardia(ventana)

    tk.Button(
        contenedor_botones, 
        text="Registrar Guardia",
        font=("Times New Roman", 12), 
        bg="snow", 
        fg="black", 
        command=ir_a_registro, 
        cursor="hand2"
    ).pack(side="left", padx=5)

    tk.Button(
        ventana, 
        text="Volver",
        font=("Times New Roman", 12), 
        bg="forestgreen", 
        fg="white", 
        command=lambda: login_guardia(ventana), 
        cursor="hand2"
    ).pack(pady=10)
