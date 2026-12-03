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


### Ejemplo Java 1.

```java
public class Main {
    public static void main(String[] args) {
        Estudiante alumno1 = new Estudiante("Camila", 4.2);
        alumno1.verificarAprobacion();
    }
}

class Estudiante {
    private String nombre;
    private double notaFinal;

    public Estudiante(String nombreInicial, double notaInicial) {
        this.nombre = nombreInicial;
        this.notaFinal = notaInicial;
    }

    public void verificarAprobacion() {
        if (this.notaFinal >= 3.0) {
            System.out.println(this.nombre + " ha aprobado la materia.");
        } else {
            System.out.println(this.nombre + " debe presentar recuperación.");
        }
    }
}
```


### Ejemplo Java 2.

```
public class Main {
    public static void main(String[] args) {
        CuentaBancaria miCuenta = new CuentaBancaria(500.0);
        double nuevoSaldo = miCuenta.retirarDinero(150.0);
        System.out.println("Saldo disponible después del retiro: $" + nuevoSaldo);
    }
}

class CuentaBancaria {
    private double saldo;

    public CuentaBancaria(double depositoInicial) {
        this.saldo = depositoInicial;
    }

    public double retirarDinero(double monto) {
        if (validarFondos(monto)) {
            this.saldo = this.saldo - monto;
        }
        return this.saldo;
    }

    private boolean validarFondos(double monto) {
        return monto > 0 && this.saldo >= monto;
    }
}
```

### Ejemplo dart 1.

```
void main() {
  Estudiante alumno1 = Estudiante('Camila', 4.2);
  alumno1.verificarAprobacion();
}

class Estudiante {
  String _nombre;
  double _notaFinal;

  Estudiante(this._nombre, this._notaFinal);

  void verificarAprobacion() {
    if (_notaFinal >= 3.0) {
      print('$_nombre ha aprobado la materia.');
    } else {
      print('$_nombre debe presentar recuperación.');
    }
  }
}
```

### Ejemplo dart 2.

```
void main() {
  CuentaBancaria miCuenta = CuentaBancaria(500.0);
  double nuevoSaldo = miCuenta.retirarDinero(150.0);
  print('Saldo disponible después del retiro: \$$nuevoSaldo');
}

class CuentaBancaria {
  double _saldo;

  CuentaBancaria(this._saldo);

  double retirarDinero(double monto) {
    if (_validarFondos(monto)) {
      _saldo = _saldo - monto;
    }
    return _saldo;
  }

  bool _validarFondos(double monto) {
    return monto > 0 && _saldo >= monto;
  }
}
```