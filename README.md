# Quality Orders

## Descripción

Quality Orders es una aplicación desarrollada en Python orientada a la gestión de pedidos y a la comprobación de reglas de negocio mediante pruebas unitarias automatizadas con Pytest.

El proyecto trabaja con un repositorio en memoria y está centrado en la validación de información, el cálculo de precios, la aplicación de descuentos, los costos de envío y la creación de pedidos.

No requiere FastAPI, bases de datos ni servicios externos.

---

## Objetivo de las pruebas

Las pruebas tienen como propósito garantizar que las reglas de negocio se ejecuten correctamente mediante pruebas unitarias automatizadas.

Se verifica principalmente:

* Validación de los datos ingresados.
* Normalización de la información.
* Cálculo de subtotales.
* Aplicación de descuentos.
* Determinación de los costos de envío.
* Aplicación del envío gratuito.
* Cálculo del valor total.
* Creación correcta de pedidos.
* Identificación de pedidos duplicados.
* Asignación del estado inicial.
* Impedimento del almacenamiento de pedidos inválidos.

---

## Reglas de negocio

### RN-01 — Cliente

El nombre del cliente debe contener al menos 3 caracteres. Además, se eliminan los espacios ubicados al principio y al final del nombre.

### RN-02 — Producto

El código del producto debe contar con un mínimo de 3 caracteres y debe convertirse a mayúsculas para su normalización.

### RN-03 — Precio

El precio unitario de un producto debe ser superior a 0.

### RN-04 — Cantidad

La cantidad solicitada debe encontrarse entre 1 y 20 unidades, incluyendo ambos valores.

### RN-05 — Subtotal

El subtotal se obtiene multiplicando el precio unitario por la cantidad solicitada:

```text
subtotal = precio unitario × cantidad
```

### RN-06 — Descuento

El porcentaje de descuento se determina según el valor del subtotal:

* Menos de 100000: 0%.
* Desde 100000 hasta menos de 500000: 10%.
* Desde 500000 en adelante: 15%.

### RN-07 — Zona de envío

Solo se aceptan las siguientes zonas:

* local
* regional
* nacional

La zona ingresada se normaliza convirtiéndola a minúsculas.

### RN-08 — Costo de envío

Los valores establecidos para cada zona son:

| Zona     | Costo |
| -------- | ----: |
| Local    |  8000 |
| Regional | 15000 |
| Nacional | 25000 |

### RN-09 — Envío gratis

Si el valor total después de aplicar el descuento es igual o superior a 700000, el pedido obtiene envío gratuito.

### RN-10 — Total

El valor final del pedido se determina mediante:

```text
total = subtotal - descuento + envío
```

### RN-11 — Duplicidad

El sistema no permite registrar dos pedidos que utilicen el mismo código de pedido.

### RN-12 — Estado inicial

Todo pedido creado correctamente debe comenzar con el estado:

```text
pending
```

---

## Tecnologías

El proyecto utiliza:

* Python
* Pytest
* Git

No se emplean bases de datos, FastAPI ni servicios externos.

---

## Requisitos

Para ejecutar el proyecto se necesita:

* Python 3.x
* pip
* Git

Se recomienda trabajar utilizando un entorno virtual para mantener aisladas las dependencias del proyecto.

---

## Instalación

### 1. Crear y acceder al proyecto

```bash
mkdir quality-orders

cd quality-orders
```
