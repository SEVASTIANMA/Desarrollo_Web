# Ejercicio Práctico StarUML: Especificación de Flujos Alternos y Excepciones

## Objetivo
Complementar un diagrama de casos de uso con su plantilla textual de flujo principal, flujo alterno y postcondiciones.

## Caso de Uso: `Cancelar Cita Programada`
- **Actor Principal:** `Cliente`
- **Precondición:** Existe una cita activa asociada al cliente.
- **Flujo Principal:**
  1. El cliente selecciona la cita en su agenda semanal.
  2. El sistema solicita confirmación de cancelación.
  3. El cliente confirma y el sistema libera el bloque horario.
- **Flujo Alterno (Cancelación tardía):**
  - En el paso 2, si faltan menos de 30 minutos para la cita, el sistema muestra advertencia de política de cancelación antes de proceder.
- **Postcondición:** El estado de la cita pasa a `Cancelada` y el horario vuelve a estar disponible.
