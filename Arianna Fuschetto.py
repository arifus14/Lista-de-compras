productos = []
precios = []
acum = 0

producto = input("Ingrese el nombre del producto (`fin` para terminar): ")

while producto = "fin":
    precio = float(input(f"Ingrese el precio de {producto}: "))
    productos.append(producto)
    precios.append(precio)
    acum += precio

    print("Carrito de compras:")
   for producto in productos:
    print(producto)
print(f"\nTotal de la compra: ${acum:.2f}\n")

    producto = input("Ingrese el nombre del producto (`fin` para terminar): ")
