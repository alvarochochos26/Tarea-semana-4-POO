# Sistema básico de restaurante

Alvaro LIsandro Chochos Astudillo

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

- `producto.py`: clase `Producto`, con nombre, categoría y precio.
- `cliente.py`: clase `Cliente`, con nombre, cédula y mesa.
- `restaurante.py`: clase `Restaurante`, que guarda las listas de productos y clientes y los muestra.
- `main.py`: crea los objetos, los agrega al restaurante y ejecuta el programa.

## Cómo ejecutarlo
```
cd restaurante_app
python main.py
```

## Reflexión
Separar el proyecto en módulos me ayudó a ubicar cada cosa en su lugar. Si quiero cambiar los datos de un cliente, abro `cliente.py` y no toco nada más. Cada clase hace una sola tarea, así que los errores se encuentran más rápido y el programa puede crecer sin quedar todo mezclado en un solo archivo.
