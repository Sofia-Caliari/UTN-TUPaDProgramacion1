# Definir credenciales fijas en el código

usuario_correcto = "alumno"
clave_correcta = "python123"

#Permitir máximo 3 intentos para ingresar usuario y clave

intentos = 0
opcion = 0    

while intentos <3:
    usuario = input("Ingrese su usuario: ") 
    clave = input("Ingrese su clave: ")

# Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir

    if usuario == usuario_correcto and clave == clave_correcta: 
        print("Clave y usuario correctos!")         
        intentos = 3
        while opcion != 4:
            print("Menu")
            print("1.Estado")
            print("2.Cambiar clave")
            print("3.Mensaje motivacional")
            print("4.Salir")

            seleccion = input("Elija una opcion (1/2/3/4): ")
            if seleccion.isdigit():
                opcion = int(seleccion)

                if opcion == 1:
                    print("Estado: Inscripto")
                elif opcion == 2:
                    nueva_clave = input("Ingrese nueva clave: ")
                elif opcion == 3:
                    print("No te rindas!")
                elif opcion == 4:
                    print("Chau.")
                else:
                    break


    else:
        intentos += 1
        if intentos < 3:
            print(f"Intento: {intentos}/3 Error ingrese nuevamente su clave y contraseña: ")
        if intentos == 3:
            print("Cuenta bloqueada")


# No estoy pudiendo hacer el cambio de clave. No quiero recurrir a al IA, pero leyendo los apuntes tampoco logro comprender. 