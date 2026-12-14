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
| `main` | Delegar en la CLI y devolver su código de salida. |
| `run` | Crear la lista de la sesión, mostrar el menú y ejecutar la opción elegida con funciones de entrada y salida inyectables. |
| `prompt_transaction` | Pedir el importe y la categoría y pasar los datos al servicio de registro, que valida el movimiento mediante el modelo antes de agregarlo. |
| `show_history` | Mostrar los movimientos en orden de registro o indicar que el historial está vacío. |
| `calculate_totals` | Sumar por separado los ingresos y los gastos, y calcular el saldo como ingresos menos gastos. |
| `show_summary` | Mostrar el total de ingresos, el total de gastos y el saldo como importes en PEN con `S/.`. |

## Flujo de funcionamiento

1. Iniciar con una lista de movimientos vacía y mostrar el menú.
2. Leer la opción elegida. El usuario puede registrar un ingreso, registrar un gasto, consultar el historial, ver el saldo, ver el resumen financiero o salir.
3. Al registrar un movimiento, quitar los espacios exteriores del importe y permitir `cancelar` en ese campo. Verificar que el importe contenga dígitos ASCII y, si hay punto decimal, que tenga dígitos a ambos lados. Rechazar notación científica, separadores de miles, coma decimal y signo positivo explícito.
4. Convertir el importe a `Decimal` y solicitar la categoría. El modelo valida el importe y la categoría, incluidos los ceros decimales adicionales que no cambian el valor. El servicio agrega solo movimientos completos y válidos.
5. Volver al menú después de cada operación. Si la opción o algún dato es inválido, mostrar un mensaje antes de volver. Si se cancela el registro, volver sin agregar un movimiento.
6. Terminar con código `0` al elegir salir o recibir EOF, o con código `130` ante una interrupción de teclado. Descartar los datos de un registro incompleto.

## Limitaciones de la primera versión

- La aplicación se ejecutará en la consola con Python 3.13. La interfaz web y la autenticación quedan fuera del alcance.
- Los movimientos se guardarán temporalmente en memoria y se perderán al cerrar la aplicación. La primera versión no usará una base de datos.
- La interfaz estará en español y mostrará los importes en soles peruanos (PEN) con `S/.`.
