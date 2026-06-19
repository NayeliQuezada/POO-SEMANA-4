from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

producto1 = Producto(
    "Parrillada de cuatro",
    "Plato a la carta",
    "$35.00"
)

producto2 = Producto(
    "Limonada",
    "Bebida",
    "$3.00"
)

cliente1 = Cliente(
    "John Quezada",
    "johnmena@correoo.com"
)

restaurante = Restaurante()

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_cliente(cliente1)

print("=== PRODUCTOS REGISTRADOS ===")
restaurante.mostrar_productos()

print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()