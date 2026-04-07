
nombre_operador = input("Ingrese nombre: ")                  # Pedir nombre del operador (solo letras).

while not nombre_operador.isalpha():
    print("Ingrese solo letras!")
    nombre_operador = input("Ingrese nombre: ")
print(f"Bienvenido/a: {nombre_operador}")

lunes1 = ""; lunes2 = ""; lunes3 = ""; lunes4 = ""
martes1 = ""; martes2 = ""; martes3 = ""

opcion = 0               # Menú repetitivo hasta salir:
while opcion != "5":
    print("Menú")
    print("1. Reservar turno.")
    print("2. Cancelar turno.")
    print("3. Ver agenda del día.")
    print("4. Ver resumen general.")
    print("5. Cerrar sistema.")
    
    opcion = input("Selecciones una opcion: ")
    print(f"Opcion: {opcion}")

    if opcion == "1":                                # Reservar turno
        dia = input("Elegir día: 1=Lunes, 2=Martes: ")
        nombre_paciente = input("Nombre del paciente: ")
        while not nombre_paciente.isalpha():
            print("Ingrese solo letras!")
            nombre_paciente = input("Ingrese nombre: ")

        if dia == "1":     # Corroborar que el paciente no tenga turno ese dia o esté libre
            if nombre_paciente == lunes1 or nombre_paciente == lunes2 or nombre_paciente == lunes3 or nombre_paciente == lunes4:
                print(f"El paciente: {nombre_paciente} ya tiene turno ese día.")
            elif lunes1 == "": lunes1 = nombre_paciente
            elif lunes2 == "": lunes2 = nombre_paciente
            elif lunes3 == "": lunes3 = nombre_paciente
            elif lunes4 == "": lunes4 = nombre_paciente
            else:
                print("No hay mas lugar para el lunes.")
        elif dia == "2":
            if nombre_paciente == martes1 or nombre_paciente == martes2 or nombre_paciente == martes3:
                print(f"Error: {nombre_paciente} ya tiene turno ese día.")
            elif martes1 == "": martes1 = nombre_paciente
            elif martes2 == "": martes2 = nombre_paciente
            elif martes3 == "": martes3 = nombre_paciente
            else:
                print("No hay mas lugar el martes.")              


    elif opcion == "2":               # Cancelar turno
        dia = input("Elegir día a cancelar 1=Lunes, 2=Martes: ")
        nombre_paciente = input("Nombre del paciente a cancelar: ")
        while not nombre_paciente.isalpha():
            print("Ingrese solo letras!")
            nombre_paciente = input("Ingrese nombre del paciente a cancelar: ")

        encontrado = False

        if dia == "1":                    # Si lo encuentra lo cancela
            if nombre_paciente == lunes1:
                lunes1 = ""
                encontrado = True
            elif nombre_paciente == lunes2:
                lunes2 = "" 
                encontrado = True
            elif nombre_paciente == lunes3:
                lunes3 = "" 
                encontrado = True
            elif nombre_paciente == lunes4:
                lunes4 = ""
                encontrado = True

        elif dia == "2":
            if nombre_paciente == martes1:
                martes1 = ""
                encontrado = True
            elif nombre_paciente == martes2:
                martes2 = ""
                encontrado = True
            elif nombre_paciente == martes3:
                martes3 = ""
                encontrado = True

        if not encontrado:
            print("Paciente no encontrado")

    elif opcion == "3":                 # ver cantidad de turnos para cada dia 
        dia = input("Ver agenda: (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"3: {martes3 if martes3 != '' else '(libre)'}")
        
    elif opcion == "4":                     # contar la cantidad total de turnos para ese dia 
        cantidad_lunes = 0
        cantidad_martes = 0
        if lunes1 != "": cantidad_lunes += 1
        if lunes2 != "": cantidad_lunes += 1
        if lunes3 != "": cantidad_lunes += 1
        if lunes4 != "": cantidad_lunes += 1
        if martes1 != "": cantidad_martes += 1
        if martes2 != "": cantidad_martes += 1
        if martes3 != "": cantidad_martes += 1
        print(f"Lunes: {cantidad_lunes} turnos ocupados, {4-cantidad_lunes} turnos libres.")
        print(f"Martes: {cantidad_martes} turnos ocupados, {3-cantidad_martes} turnos libres.")

    elif opcion == "5":
        print("Sistema cerrado.")