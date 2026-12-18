# Sistema básico de restaurante

## Autor

Alvaro Lisandro Chochos Astudillo

## Descripción
Programa en Python que registra los productos y los clientes de un restaurante y los muestra por consola. Está hecho con programación orientada a objetos y dividido en módulos.

## Estructura del proyecto
```
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

## Clases

### Producto
Representa los productos que ofrece el restaurante.

### Cliente
Representa a los clientes registrados.

### Restaurante
Gestiona los productos y clientes del sistema.

## Cómo ejecutarlo
```
cd restaurante_app
python main.py
```

## Reflexión
Separar el proyecto en módulos me ayudó a ubicar cada cosa en su lugar. Si quiero cambiar los datos de un cliente, abro `cliente.py` y no toco nada más. Cada clase hace una sola tarea, así que los errores se encuentran más rápido y el programa puede crecer sin quedar todo mezclado en un solo archivo.
