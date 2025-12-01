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

