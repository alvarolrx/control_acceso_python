"""
Script: control_acceso.py
Descripción: Sistema de simulación de login y menú de gestión de usuario.
Autor: [Tu Nombre Aquí]
Fecha: 2024
"""

import time

usuario_correcto = "admin"
clave_correcta = "1234"
acceso_concedido = False  


print("      SISTEMA DE CONTROL DE ACCESO     ")
while not acceso_concedido:
    input_usuario = input("Usuario: ")
    input_clave = input("Contraseña: ")

    if input_usuario == usuario_correcto and input_clave == clave_correcta:
        print("\nVerificando credenciales...", end="")
        time.sleep(1) 
        print("\r¡Bienvenido al sistema!")
        acceso_concedido = True
    else:
        print("Error: Usuario o contraseña incorrectos. Intente de nuevo.\n")


while True:
    print("-" * 30)
    print("       MENÚ DE USUARIO       ")
    print("-" * 30)
    print("1. Ver perfil")
    print("2. Cambiar contraseña")
    print("3. Salir")
    
    opcion = input("\n>> Seleccione una opción: ")

    if opcion == "1":

        print(f"\n[INFO] Usuario actual: {usuario_correcto}")
        print("[INFO] Rol: Administrador")
    
    elif opcion == "2":

        nueva_clave = input("\nIngrese la nueva contraseña: ")

        if len(nueva_clave) > 0:
            clave_correcta = nueva_clave  

            print(" Contraseña actualizada con éxito.")
        else:
            print("La contraseña no puede estar vacía.")

    elif opcion == "3":
        print("\nCerrando sesión... Hasta pronto.")
        break  
        
    else:
        print("\n Opción no válida. Por favor, elija 1, 2 o 3.")