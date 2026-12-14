---
name: architecture-review
description: Revisa la arquitectura de un proyecto a partir de su repositorio. Úsala cuando se solicite evaluar decisiones arquitectónicas, límites y dependencias entre componentes, o comparar alternativas con base en los requisitos.
---

# Revisión de arquitectura

Realiza una revisión de solo lectura dentro del alcance solicitado. Cualquier modificación del sistema requiere autorización independiente.

## Procedimiento

1. **Delimita la revisión.** Consulta las instrucciones del repositorio, los requisitos y los ADR disponibles. Identifica el alcance vigente, las decisiones aceptadas y las propuestas futuras.
2. **Reconstruye la arquitectura.** Identifica los puntos de entrada y sigue los flujos representativos. Comprueba la dirección de las dependencias mediante importaciones, llamadas, manifiestos, contratos o configuración. Distingue las dependencias de código de las interacciones en ejecución cuando afecten a la conclusión.
3. **Evalúa los límites.** Localiza las responsabilidades, comprueba si cada componente agrupa comportamiento que cambia por motivos relacionados y determina cuáles dependen de detalles internos de otros. Para una dependencia incorrecta, identifica su origen y destino y cita la regla que contradice o explica su impacto concreto.
4. **Compara alternativas.** Considera conservar el diseño y aplicar el ajuste más pequeño que resuelva el problema. Evalúa cambios mayores cuando un requisito o riesgo concreto los justifique. Explica los beneficios y los costes de adopción, pruebas y mantenimiento. Señala el riesgo de sobreingeniería cuando el coste de una abstracción sea desproporcionado frente a la necesidad que cubre.
5. **Presenta la revisión.** Resume el alcance y el resultado, y prioriza los hallazgos por impacto. Si la implementación y un ADR discrepan, cita ambos. Explica qué comprobaste y qué queda por verificar. Si el diseño es adecuado dentro del alcance revisado, indícalo sin inventar hallazgos ni forzar recomendaciones.

## Formato de hallazgo

- **Identificador** — Único en el informe, por ejemplo, `AR-01`.
- **Título** — Describe la condición observada.
- **Tipo** — Defecto confirmado, riesgo potencial o recomendación opcional.
- **Severidad** — `Critical`, `High`, `Medium`, `Low` o `Info`.
- **Evidencia** — Cita la ruta del archivo y, cuando esté disponible, la línea o el símbolo pertinente.
- **Descripción del problema** — Explica la discrepancia, la condición de riesgo o la oportunidad observada.
- **Impacto arquitectónico** — Indica el requisito, flujo o componente afectado y en qué condiciones.
- **Recomendación** — Propón un siguiente paso proporcional. Para un riesgo, puede bastar una verificación.
- **Limitaciones o información pendiente de verificar** — Indica qué evidencia falta y cómo comprobarla, cuando corresponda.

Clasifica como **defecto confirmado** un incumplimiento o impacto adverso demostrado. Usa **riesgo potencial** para una condición observable que podría causar daño y especifica qué debe ocurrir o verificarse. Usa **recomendación opcional** para una mejora justificada en un diseño que cumple los requisitos revisados.

Asigna la severidad según el impacto y el alcance. Usa `Critical` para consecuencias sistémicas graves, `High` para un requisito o flujo principal gravemente afectado, `Medium` para un impacto relevante pero acotado, `Low` para un impacto menor e `Info` para una oportunidad opcional. En los riesgos, indica por separado las condiciones de materialización.

## Criterios de validación

| Escenario | Resultado esperado |
| --- | --- |
| Sistema sencillo con requisitos y un ADR que la implementación respeta | Confirma la adecuación dentro del alcance. Una eventual mejora opcional tiene evidencia y un beneficio concreto. |
| Repositorio de otro ecosistema con una dependencia contraria a un ADR | Identifica origen y destino, cita el código y el ADR, y explica el impacto. |
| Repositorio con documentación parcial | Sustenta lo comprobable y declara lo pendiente. La falta de evidencia, por sí sola, no convierte una hipótesis en un defecto confirmado. |
| Solicitud de corrección local | La Skill queda fuera del alcance, salvo que el usuario también solicite una revisión arquitectónica. |
