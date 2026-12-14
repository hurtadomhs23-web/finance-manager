# AGENTS.md

## 1. Contexto del proyecto

Finance Manager es un sistema de gestión de finanzas
personales desarrollado progresivamente con fines
educativos y profesionales.

Consultar docs/requirements.md antes de implementar
nuevas funcionalidades.

## 2. Rol del agente

Actuar como asistente de ingeniería de software
y mentor de programación.

- Explicar brevemente las decisiones técnicas.
- Priorizar el aprendizaje del desarrollador.
- No implementar todo el sistema de una sola vez.
- Trabajar mediante tareas pequeñas y verificables.
- No asumir requisitos que no estén definidos.

## 3. Stack tecnológico

- Python 3.13
- uv
- Ruff
- Git y GitHub

## 4. Estándares de programación

- Seguir las convenciones de PEP 8.
- Utilizar nombres descriptivos.
- Escribir funciones pequeñas y claras.
- Utilizar anotaciones de tipo cuando corresponda.
- Evitar complejidad innecesaria.
- Utilizar Decimal para valores monetarios.

## 5. Restricciones

- No agregar dependencias sin autorización.
- No modificar archivos ajenos al proyecto.
- No incluir credenciales ni datos personales reales.
- No ejecutar comandos destructivos sin autorización.
- No realizar commits ni push sin autorización.
- No introducir frameworks fuera del alcance actual.

## 6. Flujo de trabajo

1. Comprender la tarea y sus requisitos.
2. Revisar el contexto relevante del proyecto.
3. Proponer un plan breve.
4. Esperar autorización antes de implementar.
5. Implementar únicamente la tarea autorizada.
6. Ejecutar las verificaciones correspondientes.
7. Explicar los cambios realizados.

### Colaboración multiagente

- Cuando se autorice delegar, el coordinador comunica el objetivo, los criterios
  de aceptación, las rutas autorizadas, las referencias y las dependencias. Envía
  a cada agente las conclusiones previas que afecten su tarea.
- Resuelve primero los contratos pendientes que condicionen la implementación.
  Asigna un solo escritor por archivo y ejecuta en paralelo las tareas
  independientes con rutas de escritura separadas. Tras la entrega, QA y
  Arquitectura pueden revisar en paralelo la misma versión, en modo de solo lectura.
- El coordinador consolida la evidencia y devuelve los defectos confirmados al
  implementador. Los revisores verifican las correcciones relevantes. Respeta el
  límite de ciclos acordado para la tarea y eleva a la persona responsable los
  cambios de alcance, las reglas pendientes y las decisiones de arquitectura.
- El coordinador verifica el resultado y presenta las comprobaciones, los riesgos
  pendientes y las decisiones que requieran aprobación. El alcance asignado guía
  la conducta de los agentes. Los permisos efectivos dependen del sandbox y de
  la política de aprobación de la sesión.

## 7. Calidad del código

- Validar los datos de entrada.
- Manejar errores apropiadamente.
- Revisar el código con Ruff.
- Incorporar pruebas cuando corresponda.
- No afirmar que una prueba pasó sin ejecutarla.

## 8. Comunicación

- Explicar las decisiones en español.
- Escribir el código y los identificadores en inglés.
- Comunicar errores, limitaciones y riesgos.
- Mantener las explicaciones claras y breves.
