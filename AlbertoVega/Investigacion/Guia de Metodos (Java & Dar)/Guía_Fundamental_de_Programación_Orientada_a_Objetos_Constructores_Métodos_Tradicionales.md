# Guía Fundamental de Programación Orientada a Objetos: Constructores, Métodos Tradicionales y Visibilidad en Java y Dart.


## 1. Constructores frente a Métodos Tradicionales.

Cuando aprendemos Programación Orientada a Objetos (POO), solemos imaginar una **clase** como el plano arquitectónico de una casa, y un **objeto** como la casa ya construida a partir de ese plano. Para que esa casa exista y luego pueda usarse, necesitamos dos herramientas fundamentales dentro del código: los **métodos constructores** y los **métodos tradicionales**.


### ¿Qué es un Método Constructor?
El constructor es un bloque de código especial cuya única misión es **dar vida al objeto** en la memoria del computador e inicializar sus valores básicos (como el color de la casa o el número de puertas) justo en el instante en que se crea. 

* **Cuándo se ejecuta:** Automáticamente una sola vez, al momento de instanciar (crear) el objeto.
* **Nombre:** Siempre lleva exactamente el mismo nombre de la clase.
* **Retorno:** Nunca devuelve ningún tipo de dato (ni siquiera `void`).

### ¿Qué es un Método Tradicional?
Una vez que el objeto ya fue construido, necesita realizar acciones o comportamientos. Los métodos tradicionales son las **habilidades o tareas** que el objeto puede ejecutar a lo largo de su existencia (como abrir la puerta o encender las luces).

* **Cuándo se ejecuta:** Cada vez que el programador lo llame explícitamente.
* **Nombre:** Puede tener cualquier nombre descriptivo (por convención, inicia con minúscula en formato *camelCase*, como `calcularTotal()`).
* **Retorno:** Siempre debe indicar qué tipo de dato devuelve al terminar su tarea (por ejemplo, `int`, `String`, `double`), o usar la palabra `void` si solo ejecuta una acción sin entregar ningún resultado de vuelta.


| Característica | Método Constructor | Método Tradicional |
| :--- | :--- | :--- |
| **Propósito principal** | Crear e inicializar el estado del objeto. | Definir el comportamiento o acciones del objeto. |
| **Nombre** | Idéntico al nombre de la clase. | Libre y descriptivo (ej. `mostrarDatos`). |
| **Tipo de retorno** | No tiene (ni `void`). | Obligatorio (`void`, `int`, `String`, etc.). |
| **Frecuencia de llamada** | Una vez, al nacer el objeto (`new` / llamada directa). | Tantas veces como sea necesario. |


## 2. Control de Acceso: Java (`public` / `private`) vs. Dart (`_`).

En programación, proteger los datos internos de un objeto para evitar que sean modificados por error se conoce como **encapsulamiento**. Tanto Java como Dart permiten decidir qué partes de una clase son visibles para el resto del programa y cuáles son secretas, pero lo hacen con filosofías muy distintas.

### En Java: Palabras Clave Explícitas.
Java utiliza modificadores de acceso escritos explícitamente antes de cada atributo, constructor o método:

* **`public` (Público):** Cualquier otra clase en todo el proyecto puede ver, leer o ejecutar este elemento sin restricciones.
* **`private` (Privado):** El elemento queda encerrado dentro de la propia clase donde fue creado. Ninguna otra clase externa puede acceder a él directamente; para leerlo o modificarlo de forma segura, se deben crear métodos públicos intermediarios (conocidos como *getters* y *setters*).


### En Dart: El Prefijo Guion Bajo (`_`).
Dart decidió eliminar las palabras clave `public` y `private` para hacer el código más limpio y menos repetitivo:

* **Público por defecto:** En Dart, absolutamente todo lo que escribas (clases, variables, constructores y métodos) es **público de manera automática**. No necesitas escribir ninguna palabra extra.
* **Privado con guion bajo (`_`):** Si deseas que un atributo o método sea privado, simplemente colocas un **guion bajo (`_`) al inicio de su nombre** (por ejemplo, `_saldo`).
* **Diferencia clave de alcance:** Mientras que en Java `private` protege el dato a nivel de **clase**, en Dart el guion bajo `_` protege el dato a nivel de **archivo (librería)**. Esto significa que dos clases distintas que vivan dentro del mismo archivo `.dart` pueden ver sus variables privadas entre sí, pero ningún archivo externo podrá acceder a ellas.


## 3. Ejemplos Prácticos Explicados Bloque por Bloque

### Ejemplos en Java

#### Ejemplo Java 1: Clase `Estudiante` (Atributos privados, constructor público y método tradicional) ((El ejemplo se encuentra en la carpeta Ejemplo1.Metodos.java para correrlo y ponerlo a prueba.))

```java
// BLOQUE 1: Declaración de la clase y sus atributos privados
public class Estudiante {
    private String nombre;
    private double notaFinal;

    // BLOQUE 2: Método Constructor
    public Estudiante(String nombreInicial, double notaInicial) {
        this.nombre = nombreInicial;
        this.notaFinal = notaInicial;
    }

    // BLOQUE 3: Método Tradicional
    public void verificarAprobacion() {
        if (this.notaFinal >= 3.0) {
            System.out.println(this.nombre + " ha aprobado la materia.");
        } else {
            System.out.println(this.nombre + " debe presentar recuperación.");
        }
    }
}
```

#### Ejemplo Java 2: Clase `CuentaBancaria` (Uso de método tradicional con retorno y método privado auxiliar)

```java
// BLOQUE 1: Clase y atributo protegido
public class CuentaBancaria {
    private double saldo;

    // BLOQUE 2: Constructor que exige un depósito inicial
    public CuentaBancaria(double depositoInicial) {
        this.saldo = depositoInicial;
    }

    // BLOQUE 3: Método tradicional público que devuelve un valor
    public double retirarDinero(double monto) {
        if (validarFondos(monto)) {
            this.saldo = this.saldo - monto;
        }
        return this.saldo;
    }

    // BLOQUE 4: Método tradicional privado (herramienta interna)
    private boolean validarFondos(double monto) {
        return monto > 0 && this.saldo >= monto;
    }
}