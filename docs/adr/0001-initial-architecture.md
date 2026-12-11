# ADR 0001 — Arquitectura inicial por capas

- **Fecha** `2026-12-11`
- **Estado** `Accepted`

## Contexto

Finance Manager es un proyecto educativo de gestión de finanzas personales. El repositorio contiene un punto de entrada de consola y un diseño inicial para registrar y consultar movimientos. La arquitectura debe permitir implementar la primera versión en tareas pequeñas y verificables, y facilitar una evolución gradual cuando se aprueben nuevos requisitos. [Diseño inicial](../design.md)

## Requisitos y restricciones actuales

- La versión 1.0 será una CLI en Python 3.13. Los movimientos se guardarán en memoria durante la sesión y los importes se expresarán en soles peruanos (PEN). La base de datos, la interfaz web y la autenticación quedan fuera del alcance.
- La CLI permitirá registrar ingresos y gastos, clasificarlos por categoría, consultar el historial, ver el saldo y el resumen financiero, y salir.
- Cada movimiento debe tener un tipo válido, una categoría con contenido y un importe finito y positivo representado con `Decimal`. El saldo es la suma de los ingresos menos la suma de los gastos.
- Se mantendrán `uv` para la gestión del proyecto, Ruff para la revisión del código y `unittest`, de la biblioteca estándar, para las pruebas iniciales. Agregar dependencias requiere autorización.

[Requisitos del sistema](../requirements.md) · [Instrucciones del proyecto](../../AGENTS.md)

## Alternativas consideradas

| Alternativa | Ventaja para el proyecto | Desventaja y coste inicial |
| --- | --- | --- |
| Arquitectura por capas ligera | Separa la consola, las operaciones y las reglas de negocio con pocos módulos. La lógica se puede probar sin simular la consola. | Coste bajo. Las fronteras dependen de mantener la dirección de las importaciones. |
| Clean Architecture | Organiza las dependencias hacia las reglas y los casos de uso, lo que facilita aislarlos de frameworks y persistencia. | Coste medio a alto. Una aplicación completa de sus fronteras añadiría contratos y conversiones para operaciones que por ahora usan una lista. |
| Arquitectura hexagonal | Define puertos y adaptadores para conectar interfaces de usuario y mecanismos de persistencia con las operaciones. | Coste medio. Incorporar puertos y adaptadores desde el inicio añadiría interfaces y código para conectarlos en una versión con una sola entrada y almacenamiento en memoria. |

## Decisión

Adoptar una arquitectura por capas ligera dentro de un único paquete Python. La CLI gestionará la interacción, los servicios coordinarán las operaciones y el modelo validará las reglas propias de cada movimiento. El punto de entrada conservará el comando `finance-manager` configurado en `pyproject.toml`.

La lista de movimientos se creará al iniciar la CLI y se pasará explícitamente a las operaciones que la necesiten. Esta estructura mantiene visible el flujo de los datos, permite probar las reglas con listas pequeñas y pospone la creación de un contrato de persistencia hasta que exista un requisito que lo justifique.

## Estructura de directorios propuesta

```text
finance-manager/
├── docs/
│   ├── adr/
│   │   └── 0001-initial-architecture.md
│   ├── design.md
│   └── requirements.md
├── src/
│   └── finance_manager/
│       ├── __init__.py
│       ├── cli.py
│       ├── models.py
│       └── services.py
├── tests/
└── pyproject.toml
```

## Responsabilidades y dependencias

| Componente | Responsabilidad |
| --- | --- |
| `__init__.py` | Exponer el punto de entrada y delegar la ejecución en `cli.py`. |
| `cli.py` | Crear la lista de la sesión, controlar el menú, convertir el texto del importe a `Decimal` y presentar resultados y errores. |
| `services.py` | Recibir la lista, registrar movimientos válidos, consultar el historial en orden de registro y calcular los totales y el saldo. |
| `models.py` | Definir la `dataclass` `Transaction` y garantizar que cada instancia tenga un tipo válido, un importe finito y positivo y una categoría con contenido. |
| `tests/` | Verificar el modelo y los servicios con `unittest`, incluidas las entradas inválidas y el cálculo del saldo. |

Las dependencias de ejecución siguen la dirección `__init__.py` → `cli.py` → `services.py` → `models.py`. El modelo usa la biblioteca estándar. Los servicios operan sobre los datos recibidos. La CLI presenta los resultados de las operaciones. Las pruebas importan los módulos que verifican.

## Consecuencias

### Positivas

- Las reglas de los movimientos y los cálculos pueden probarse independientemente del menú.
- Una futura API puede reutilizar las operaciones y las validaciones del modelo.
- El historial y el resumen se obtienen de la misma lista, lo que evita mantener acumuladores separados.

### Negativas

- Los servicios conocen la representación en memoria. Incorporar persistencia requerirá revisar sus dependencias y cómo se consultan los movimientos.
- Calcular los totales recorre la lista completa. El tiempo de cálculo crece con el número de movimientos.
- La separación entre capas requiere disciplina al revisar cambios, especialmente al decidir dónde validar datos y dónde presentar errores.

## Criterios de evolución

| Necesidad futura aprobada | Cambio que justificaría |
| --- | --- |
| Acceder a los movimientos desde una API | Incorporar FastAPI como otra entrada a los servicios y mantener en esa interfaz la conversión entre solicitudes, respuestas y datos internos. |
| Conservar datos entre sesiones, atender escrituras concurrentes o consultar historiales grandes | Definir un contrato de almacenamiento a partir de las operaciones que lo necesiten. Incorporar PostgreSQL con migraciones, transacciones y tipos decimales para los importes. Revisar el cálculo de totales cuando el volumen lo requiera. |
| Dar acceso a varias personas o habilitar una interfaz web | Definir autenticación y separación de datos para el acceso multiusuario. Conectar el frontend a la API mediante un contrato de solicitudes y respuestas. |
| Reproducir el entorno en distintos equipos o desplegar la aplicación | Incorporar Docker para el empaquetado. Al desplegar en la nube, definir la configuración, la gestión de secretos y la observabilidad del servicio. |
| Sugerir categorías mediante inteligencia artificial | Incorporar un adaptador para generar sugerencias. El usuario confirma la categoría y el modelo aplica las reglas de registro. |

Si las entradas o los mecanismos de almacenamiento necesitan evolucionar de forma independiente, se podrán extraer puertos para esas fronteras. Si crecen los casos de uso y sus dependencias, se podrá revisar la separación interna con los principios de Clean Architecture.
