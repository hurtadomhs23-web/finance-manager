# Diseño inicial de Finance Manager

Finance Manager será una aplicación de consola para registrar y consultar ingresos y gastos personales. Este diseño sigue el alcance y las reglas de negocio de los [requisitos del sistema](requirements.md).

## Movimientos financieros

Cada movimiento tendrá tres campos obligatorios.

| Campo | Tipo en Python | Descripción |
| --- | --- | --- |
| `kind` | `str` | Tipo de movimiento. Los valores permitidos son `income` para ingresos y `expense` para gastos. |
| `amount` | `Decimal` | Importe en soles peruanos (PEN). Debe ser finito y mayor que cero. |
| `category` | `str` | Categoría ingresada por el usuario. Debe contener texto después de quitar los espacios de los extremos. |

## Tipos, estructuras y decisiones técnicas

- Una `dataclass` llamada `Transaction` agrupará los tres campos y permitirá acceder a ellos por nombre.
- Una `list[Transaction]` guardará los movimientos en memoria y conservará el orden de registro para consultar el historial.
- El importe se convertirá directamente del texto ingresado a `Decimal` para mantener la precisión decimal en los cálculos monetarios. Tanto los ingresos como los gastos se guardarán como importes positivos. `kind` indica cómo se aplica el importe al saldo.
- Los totales se calcularán a partir de la lista cada vez que se solicite el saldo o el resumen. De este modo, la lista será la única fuente de datos y no habrá acumuladores que mantener al registrar un movimiento.

## Funciones principales

| Función | Responsabilidad |
| --- | --- |
| `main` | Mostrar el menú, leer la opción y ejecutar la acción elegida. |
| `register_transaction` | Recibir el tipo según la opción del menú, pedir el importe y la categoría, validarlos y agregar el movimiento a la lista. |
| `show_history` | Mostrar los movimientos en orden de registro o indicar que el historial está vacío. |
| `calculate_totals` | Sumar por separado los ingresos y los gastos, y calcular el saldo como ingresos menos gastos. |
| `show_summary` | Mostrar el total de ingresos, el total de gastos y el saldo en PEN. |

## Flujo de funcionamiento

1. Iniciar con una lista de movimientos vacía y mostrar el menú.
2. Leer la opción elegida. El usuario puede registrar un ingreso, registrar un gasto, consultar el historial, ver el saldo, ver el resumen financiero o salir.
3. Ejecutar la acción. Si la opción o algún dato es inválido, mostrar un mensaje claro y permitir otro intento. El registro se agrega únicamente cuando todos sus datos son válidos.
4. Volver al menú después de cada operación hasta que el usuario elija salir.

## Limitaciones de la primera versión

- La aplicación se ejecutará en la consola con Python 3.13. La interfaz web y la autenticación quedan fuera del alcance.
- Los movimientos se guardarán temporalmente en memoria y se perderán al cerrar la aplicación. La primera versión no usará una base de datos.
- Todos los importes se registrarán y mostrarán en soles peruanos (PEN).
