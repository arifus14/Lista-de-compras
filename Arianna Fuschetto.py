productos = []
precios = []
acum = 0

producto = input("Ingrese el nombre del producto (`fin` para terminar): ")

while producto != "fin":
    precio = float(input("Ingrese el precio de {producto}: "))
    productos.append(producto)
    precios.append(precio)
    acum += precio
    producto = input("Ingrese el nombre del producto (`fin` para terminar): ")


    print("Carrito de compras:")
for producto in productos:
    print(producto)
print("Total de la compra:", acum)

    

