# Investigación: Modificadores de Visibilidad y Encapsulamiento en UML

## 1. Definición
La **visibilidad** en UML determina qué partes del sistema pueden acceder directamente a los atributos y operaciones de una clase, materializando el principio de **encapsulamiento** de la programación orientada a objetos.

---

## 2. Símbolos Estándar en StarUML
1. **`+` Público (`public`):** Accesible desde cualquier otra clase del sistema.
2. **`-` Privado (`private`):** Accesible únicamente dentro de la propia clase que lo define.
3. **`#` Protegido (`protected`):** Accesible dentro de la propia clase y sus subclases heredadas.
4. **`~` Paquete (`package`):** Accesible para clases ubicadas dentro del mismo paquete o módulo.

---

## 3. Ejemplo Conceptual

```text
+----------------------------------+
|           CuentaUsuario          |
+----------------------------------+
| - claveHash: String              |
| # intentosFallidos: Int          |
| + nombreUsuario: String          |
+----------------------------------+
| + autenticar(clave: String): Bool|
| - bloquearCuenta(): void         |
+----------------------------------+

```

---

## 4. Cuadro Comparativo: Atributos Públicos vs. Encapsulados

| Criterio | Atributos Públicos (`+`) | Atributos Privados (`-`) con Métodos |
| :--- | :--- | :--- |
| **Integridad de Datos** | Cualquier módulo puede asignar valores inválidos. | Se validan reglas antes de modificar el estado. |
| **Acoplamiento** | Alto; cambiar el tipo interno rompe clases externas. | Bajo; la interfaz pública se mantiene estable. |
| **Trazabilidad UML** | Útil solo en estructuras simples o constantes. | Estándar recomendado para entidades de negocio. |

---

## 5. Análisis de Complejidad

* **Mantenibilidad del Sistema:** Aplicar visibilidad restrictiva (`-` y `#`) en StarUML reduce efectos colaterales al escalar el proyecto, facilitando pruebas unitarias y control de errores en lenguajes como Python y Dart.

---

## 6. Conclusión
Representar correctamente los símbolos de visibilidad en los diagramas de clases de StarUML asegura que el diseño respete el encapsulamiento desde antes de escribir la primera línea de código.