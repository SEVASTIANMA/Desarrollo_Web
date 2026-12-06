# Ejercicio Práctico StarUML: Herencia y Agregación

## Objetivo
Modelar roles de usuario mediante herencia y agrupar recursos independientes mediante agregación en StarUML.

## Estructura del Modelo
1. **Superclase `Persona`**
   - `- id: String`
   - `- nombre: String`
   - `- telefono: String`
2. **Subclases (Generalización hacia `Persona`)**
   - `Cliente` (`- correo: String`, `+ solicitarCita(): void`)
   - `Administrador` (`- cargo: String`, `+ configurarHorario(): void`)
3. **Agregación (`o---`)**
   - `Sucursal` `1` `o---` `1..*` `Servicio` (si se cierra una sucursal, los servicios definidos en el catálogo siguen existiendo).
   