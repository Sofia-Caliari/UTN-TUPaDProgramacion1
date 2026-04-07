energia = 100
tiempo = 12
cerraduras_abiertas = 0 
alarma = False
codigo_parcial = ""
racha = 0

nombre_agente = input("Ingrese nombre del agente: ")       # Pedir nombre del agente y validar con .isalpha

while not nombre_agente.isalpha():
    print("Ingrese solo letras!")
    nombre_agente = input("Ingrese nombre del agente: ")
print(f"Bienvenido/a: {nombre_agente}!")


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:                   # Menú de acciones (se repite mientras el juego siga)
    print(f"Eneria: {energia},Tiempo: {tiempo},Cerraduras abierta: {cerraduras_abiertas}")
    print("MENÚ")
    print("1. Forzar cerradura (costo: -20 energía,-2 tiempo)")
    print("2. Hackear panel (costo: -10 energía, -3 tiempo)")
    print("3. Descansar (costo: +15 energía, -1 tiempo).")
    
    opcion = input("Elija una opcion 1/2/3: ")

    while not opcion.isdigit() or opcion not in ["1","2","3"]:            
            opcion = input("Numero invalido! Ingrese 1/2/3: ")


    if opcion == "1":                                  # 1. Forzar cerradura
        racha += 1
        energia -= 20
        tiempo -= 2       

        if racha == 3:
            print("La cerradura se trabó!")
            alarma = True
        else:
            print("Intentando forzar!")

        if energia <40:
            print("Riesgo de alarma!")
            numero = input("Ingrese un numero 1/2/3: ")
            while not numero.isdigit() or numero not in ["1","2","3"]:
                numero = input("Numero invalido! Ingrese 1/2/3: ")
            if numero == 3:
                alarma = True
            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura abierta!")

    elif opcion == "2":
            racha = 0 
            print("Hackeando papel.")
            energia -= 10
            tiempo -= 3

    elif opcion == "3":
            racha = 0
            print("Descansando.")
            energia += 15
            tiempo -= 1

if cerraduras_abiertas == 3:
    print("VICTORIA!")
elif energia <= 0 or tiempo <= 0:
    print("Derrota!")
else:
    print("Bloqueo!")