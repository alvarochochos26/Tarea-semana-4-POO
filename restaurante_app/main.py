from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante 

# Crear restaurante
restaurante = Restaurante("Sabor Tropical")

# Crear productos
p1 = Producto("Maito de pescado", 7.50, "Plato principal")
p2 = Producto("Helado de Coco", 6.00, "Postre")
p3 = Producto("Jugo Natural", 2.50, "Bebida")

# Crear clientes
c1 = Cliente("Adrian Moran", "1723456985")
c2 = Cliente("María López", "1721112233")

# Agregar al sistema
restaurante.agregar_producto(p1)
restaurante.agregar_producto(p2)
restaurante.agregar_producto(p3)

restaurante.agregar_cliente(c1)
restaurante.agregar_cliente(c2)

# Mostrar información
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
