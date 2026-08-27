# Quality Orders

## Descripción

Quality Orders es un proyecto desarrollado en Python para gestionar pedidos
y validar reglas de negocio mediante pruebas unitarias automatizadas con Pytest.

El proyecto utiliza un repositorio en memoria y se enfoca en la validación,
cálculo de precios, descuentos, costos de envío y creación de pedidos.

No utiliza FastAPI, bases de datos ni servicios externos.

---

## Objetivo de las pruebas

El objetivo es verificar que las reglas de negocio funcionen correctamente
mediante pruebas unitarias automatizadas.

Las pruebas permiten comprobar:

- Validación de datos.
- Normalización de información.
- Cálculo de subtotales.
- Cálculo de descuentos.
- Cálculo de costos de envío.
- Envío gratuito.
- Cálculo del total.
- Creación de pedidos.
- Detección de pedidos duplicados.
- Estado inicial del pedido.
- No almacenamiento de pedidos inválidos.

---

## Reglas de negocio

### RN-01 — Cliente

El nombre del cliente debe tener como mínimo 3 caracteres y se eliminan
los espacios al inicio y al final.

### RN-02 — Producto

El código del producto debe tener como mínimo 3 caracteres y se normaliza
a mayúsculas.

### RN-03 — Precio

El precio unitario debe ser mayor que 0.

### RN-04 — Cantidad

La cantidad debe estar entre 1 y 20 unidades, incluyendo ambos límites.

### RN-05 — Subtotal

El subtotal se calcula mediante:

    subtotal = precio unitario × cantidad

### RN-06 — Descuento

El descuento depende del subtotal:

- Menor de 100000: 0%
- Desde 100000 hasta menos de 500000: 10%
- Desde 500000: 15%

### RN-07 — Zona de envío

Las zonas permitidas son:

- local
- regional
- nacional

La zona se normaliza a minúsculas.

### RN-08 — Costo de envío

Los costos de envío son:

| Zona | Costo |
|---|---:|
| Local | 8000 |
| Regional | 15000 |
| Nacional | 25000 |

### RN-09 — Envío gratis

Cuando el total después del descuento es mayor o igual a 700000,
el costo de envío es 0.

### RN-10 — Total

El total se calcula mediante:

    total = subtotal - descuento + envío

### RN-11 — Duplicidad

No se permite crear dos pedidos con el mismo código de pedido.

### RN-12 — Estado inicial

Todo pedido creado correctamente comienza con el estado:

    pending

---
 
## Tecnologías

- Python
- Pytest
- Git

No se utilizan bases de datos, FastAPI ni servicios externos.

---

## Requisitos

Se requiere:

- Python 3.x
- pip
- Git

Se recomienda utilizar un entorno virtual.

---

## Instalación

### 1. Crear y entrar al proyecto

```bash
mkdir quality-orders
cd quality-orders