# Ejercicio Práctico StarUML: Relaciones `<<include>>` y `<<extend>>`

## Objetivo
Diferenciar el comportamiento obligatorio del comportamiento opcional dentro de un Diagrama de Casos de Uso en StarUML.

## Escenario: Gestión de Turnos en Barbería
- **Actor:** `Cliente`
- **Caso de Uso Base:** `Agendar cita`
- **Relación `<<include>>` (obligatoria):** `Verificar disponibilidad horaria` (siempre se ejecuta al intentar agendar).
- **Relación `<<extend>>` (opcional):** `Aplicar cupón de descuento` (solo ocurre si el cliente cuenta con un código promocional).

## Regla de Dirección de Flechas en StarUML
1. En `<<include>>`, la flecha punteada apunta **desde** el caso base **hacia** el caso incluido.
2. En `<<extend>>`, la flecha punteada apunta **desde** el caso de extensión **hacia** el caso base.