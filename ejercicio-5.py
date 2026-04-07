# Paso 1: Configuración del Personaje

while True:
    personaje = input("Ingrese el nombre del personaje: ")
    if personaje.isalpha():
        break
    else: 
        print("Error: Solo se permiten letras")

vida_gladiador = 100           # estadisticas
vida_enemigo = 100
pociones = 3
daño_base = 15
daño_base_enemigo = 12
turno_gladiador = True

while vida_gladiador > 0 and vida_enemigo > 0:                             # ciclo de combate
    if turno_gladiador:
        print("Turno del gladiador.")
        print(f"Vida del gladiador: {vida_gladiador} - Vida del enemigo: {vida_enemigo} - Pociones: {pociones}")
        
        print("MENÚ")
        print("1.Ataque pesado.")
        print("2.Rafaga veloz.")
        print("3.Curar.")
        
        opcion = input("Ingrese una opcion 1/2/3: ")                               # Validación del Menú:
        while not opcion.isdigit() or opcion not in ["1","2","3"]:
            opcion = input("ERROR! Ingrese un numero valido 1/2/3: ")

    

        if opcion == "1":
            if vida_enemigo < 20:
                daño_final = daño_base * 1.5
                print("Golpe critico!")
            else:
                daño_final = daño_base

            vida_enemigo -= daño_final
            print(f"Atacaste al enemigo por {daño_final} puntos de daño!")

        elif opcion =="2":
            for x in range(3):
                vida_enemigo -= 5
                print(f"Golpe conectado por 5 de daño!")    

        elif opcion == "3":
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
                print("Sumaste 30 puntos de vida!")
            else:
                print("No quedan pociones!")

        turno_gladiador = False

    else:
        print("Turno del enemigo")       
        vida_gladiador -= daño_base
        print(f"¡El enemigo te atacó por {daño_base} puntos de daño!")

        turno_gladiador = True

if vida_gladiador > 0:
    print(f"Victoria {personaje} ha ganado la batalla!")
else:
    print("Derrota. Has caido en combate")