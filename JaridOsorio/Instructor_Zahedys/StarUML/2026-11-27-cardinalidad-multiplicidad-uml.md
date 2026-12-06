# Investigación: Cardinalidad y Multiplicidad en Diagramas de Clases UML

## 1. Definición
La **multiplicidad** (comúnmente llamada cardinalidad) en UML indica cuántas instancias de una clase pueden asociarse con una instancia de otra clase dentro de una relación estructural.

---

## 2. Notaciones Estándar en StarUML
1. **`1` (Uno exacto):** Cada instancia debe estar vinculada obligatoriamente a una única instancia relacionada.
2. **`0..1` (Cero o uno):** La relación es opcional, pero admite como máximo un elemento.
3. **`1..*` (Uno o muchos):** Debe existir al menos un elemento asociado sin límite superior.
4. **`0..*` o `*` (Cero o muchos):** Puede haber ningún elemento o múltiples elementos asociados.

---

## 3. Ejemplo Conceptual

```text
+---------------+   1        0..*   +---------------+
|   Barbero     |-------------------|     Cita      |
+---------------+                   +---------------+

```

---

## 4. Cuadro Comparativo: Multiplicidades Frecuentes en Diseño

| Notación | Significado | Ejemplo Práctico |
| :--- | :--- | :--- |
| **`1` a `1`** | Correspondencia estricta entre dos entidades. | Un `Usuario` tiene exactamente un `PerfilAcceso`. |
| **`1` a `0..*`** | Entidad principal con cero o varios registros hijos. | Un `Cliente` puede registrar cero o muchas `Citas`. |
| **`1..*` a `1..*`** | Relación muchos a muchos con participación mínima. | Varios `Aprendices` participan en varios `Proyectos`. |

---

## 5. Análisis de Complejidad

* **Impacto en Validación y Datos:** Definir multiplicidades exactas en StarUML evita inconsistencias lógicas (como citas sin cliente o facturas sin detalle) antes de construir clases o tablas en base de datos.

---

## 6. Conclusión
Especificar correctamente las multiplicidades en StarUML convierte un diagrama visual en una especificación precisa de reglas de negocio lista para codificar.