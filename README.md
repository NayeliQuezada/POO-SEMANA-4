# 🍽️ Restaurante App - Programación Orientada a Objetos en Python

## 📑 Estudiante

Nayeli Quezada

## 📖 Descripción del Proyecto

Restaurante App es una aplicación desarrollada en Python utilizando el paradigma de Programación Orientada a Objetos (POO).

El objetivo del proyecto es demostrar la creación e interacción de clases, objetos, atributos y métodos mediante un sistema básico de gestión de restaurante. La aplicación permite registrar productos y clientes y visualizar la información almacenada.

El proyecto está organizado de forma modular para facilitar el mantenimiento y la reutilización del código.

---

## 🎯 Objetivos de Aprendizaje

- Comprender el concepto de clase y objeto.
- Crear e instanciar objetos en Python.
- Definir atributos y métodos.
- Aplicar la modularización del código.
- Organizar proyectos mediante carpetas y módulos.
- Relacionar varias clases dentro de una misma aplicación.
- Aplicar buenas prácticas de programación orientada a objetos.

---

## 🏗️ Estructura del Proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py
```

### Descripción de Carpetas

| Carpeta | Función |
|----------|----------|
| modelos | Contiene las clases principales del sistema. |
| servicios | Contiene la lógica para administrar productos y clientes. |
| main.py | Punto de inicio de la aplicación. |

---

## 📚 Clases Implementadas

### Producto

Representa un producto del restaurante.

**Atributos:**

- nombre
- categoria
- precio

**Métodos:**

- mostrar_informacion()
- __str__()

---

### Cliente
Representa un cliente registrado en el sistema.

**Atributos:**

- nombre
- correo

**Métodos:**

- mostrar_informacion()
- __str__()

---

### Restaurante

Administra los productos y clientes registrados.

**Atributos:**

- productos
- clientes

**Métodos:**

- agregar_producto()
- agregar_cliente()
- mostrar_productos()
- mostrar_clientes()

---

## 🔄 Funcionamiento General

El programa realiza las siguientes acciones:

1. Crea objetos de tipo Producto.
2. Crea objetos de tipo Cliente.
3. Crea una instancia de Restaurante.
4. Registra productos en el sistema.
5. Registra clientes en el sistema.
6. Muestra la información almacenada.

## 💻 Ejecución del Programa

Ubicarse en la carpeta principal del proyecto y ejecutar:

```bash
python main.py
```

---

## 🖥️ Salida Esperada

```text
=== PRODUCTOS REGISTRADOS ===
Parrillada de cuatro - Plato a la carta - $35.00
Limonada - Bebida - $3.00

=== CLIENTES REGISTRADOS ===
John Quezada (johnmena@correoo.com)

---

## 🧩 Conceptos de Programación Orientada a Objetos Aplicados

### Clase

Una clase funciona como una plantilla para crear objetos.

Ejemplo:

```python
class Libro:
    pass
```

---

### Objeto

Un objeto es una instancia creada a partir de una clase.

### Atributos


Son las características que describen a un objeto.

Ejemplo:

```python
self.nombre
self.categoria
self.precio
```

---

### Métodos

Son las acciones que puede realizar un objeto.

Ejemplo:

```python
def mostrar_informacion(self):
    pass
```

---

### Modularización

El proyecto se encuentra dividido en varios archivos para mejorar la organización y facilitar el mantenimiento del software.

Ventajas:

- Mayor claridad.
- Reutilización de código.
- Escalabilidad.
- Mantenimiento simplificado.
- Mejor trabajo colaborativo.

---

## 🚀 Posibles Mejoras Futuras

Este proyecto puede ampliarse incorporando funcionalidades como:

- Registro de pedidos.
- Eliminación de productos.
- Búsqueda por código.
- Actualización de información.
- Persistencia de datos en archivos JSON.
- Integración con bases de datos.
- Interfaz gráfica con Tkinter.

## 👨‍💻 Tecnologías Utilizadas

- Python 3.14.x
- Programación Orientada a Objetos (POO)

---

## Reflexión
El desarrollo de este proyecto me permitió fortalecer mis conocimientos sobre Programación Orientada a Objetos en Python, comprendiendo la importancia de las clases, objetos, atributos y métodos en la construcción de aplicaciones. Además, aprendí a organizar el código de manera modular mediante carpetas y archivos independientes, lo que facilita su mantenimiento y reutilización. Este trabajo me ayudó a entender cómo interactúan diferentes clases dentro de un sistema y a aplicar buenas prácticas de programación que serán de gran utilidad en proyectos más complejos en el futuro.

## 📄 Licencia

Este proyecto puede utilizarse con fines académicos y de aprendizaje.
