# Finance Manager - Requisitos del sistema

## 1. Descripción

Sistema de gestión de finanzas personales que permite
registrar, consultar y controlar ingresos y gastos.

## 2. Objetivo

Facilitar el control de los movimientos financieros
mediante una aplicación sencilla y confiable.

## 3. Alcance de la versión 1.0

- Aplicación de consola (CLI) en español.
- Desarrollo con Python 3.13.
- Moneda: soles peruanos (PEN), mostrados como `S/.`.
- Almacenamiento temporal en memoria.
- Sin base de datos.
- Sin interfaz web.
- Sin autenticación.

## 4. Requisitos funcionales

- RF-01: Registrar ingresos.
- RF-02: Registrar gastos.
- RF-03: Clasificar movimientos por categorías.
- RF-04: Consultar el historial de movimientos.
- RF-05: Calcular el saldo disponible.
- RF-06: Mostrar un resumen financiero.
- RF-07: Salir de la aplicación.

El menú ofrece seis opciones: registrar ingreso, registrar gasto, consultar
historial, consultar saldo, mostrar el resumen financiero y salir. La categoría
se solicita al registrar cada movimiento. El comando devuelve el código `0` al
elegir salir o al recibir fin de entrada (EOF), y el código `130` ante una
interrupción de teclado.

## 5. Requisitos no funcionales

- RNF-01: Código legible y organizado.
- RNF-02: Validación de datos ingresados.
- RNF-03: Interfaz de consola fácil de utilizar.
- RNF-04: Compatibilidad con Python 3.13.
- RNF-05: Manejo adecuado de errores.

La entrada del importe acepta dígitos ASCII y un punto decimal opcional, con
dígitos a ambos lados del punto. Se eliminan los espacios exteriores. Se
rechazan la notación científica, los separadores de miles, la coma decimal y el
signo positivo explícito. Ante una opción o un dato inválido, se muestra un
mensaje y se vuelve al menú. Es posible cancelar un registro escribiendo
`cancelar` al introducir el importe. Los movimientos incompletos se descartan.

## 6. Reglas de negocio

- RN-01: Los montos deben ser mayores que cero.
- RN-02: Cada movimiento debe tener una categoría con contenido. Se eliminan
  los espacios iniciales y finales y se conservan las mayúsculas y minúsculas.
  No se exige un catálogo de categorías.
- RN-03: Cada movimiento debe ser un ingreso o gasto.
- RN-04: El saldo es igual a los ingresos menos los gastos.
- RN-05: Los montos monetarios deben manejarse con Decimal.
- RN-06: Los montos deben poder representarse exactamente con un máximo de dos
  decimales. Se permiten ceros decimales finales adicionales si no cambian el
  valor. Los montos que excedan esta precisión se rechazan sin redondeo.
- RN-07: No se establece un importe máximo para los movimientos en esta versión.

## 7. Tecnologías

- Python 3.13
- uv
- Ruff
- Git y GitHub
- Codex
