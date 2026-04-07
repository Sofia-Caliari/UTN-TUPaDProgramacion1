# Pedir nombre del cliente 

while True: 
    nombre = input("Ingrese el nombre del cliente: ")
    if nombre.isalpha():
        break
    else:
        print("Ingrese solo letras: ")

# Pedir cantidad de productos a comprar

while True:
    cant_productos = input("Ingrese la cantidad de productos a comprar: ")
    if cant_productos.isdigit() and int(cant_productos) > 0:
        cant_productos = int(cant_productos)
        break
    else:
        print("Error ingrese un numero entero positivo: ")


total_con_descuento = 0
total_sin_descuento = 0

for i in range (cant_productos):
    print(f"Producto: {i+1}")

# Pedir precio (entero, validar .isdigit()). 

    while True:
        precio = input("Ingrese precio del producto: ")
        if precio.isdigit():
            precio = int(precio)
            break
        else: 
            print("Error ingrese un nro entero: ")

# Pedir si tiene descuento S/N (validar con while, aceptar s o n en cualquier mayuscula/minuscula).

    while True: 
        descuento = input("Ingrese si tiene descuento S/N: ").lower()
        if descuento == "s" or descuento == "n":
            break
        else: 
            print("Ingrese S o N: ")

# Si tiene descuento: aplicar 10% al precio de ese producto

    total_sin_descuento = total_sin_descuento + precio

    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio

    total_con_descuento =+ precio_final

    ahorro = total_sin_descuento - total_con_descuento
    promedio = total_con_descuento / cant_productos

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cant_productos}")
print(f"Ttotal sin descuentos: {total_sin_descuento}")
print(f"Total con descuentos: {total_con_descuento}")
print(f"Ahorro: {ahorro: .2f}")
print(f"Promedio por producto: {promedio: .2f}")