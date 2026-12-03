# Guía Fundamental de Programación Orientada a Objetos: Constructores, Métodos Tradicionales y Visibilidad en Java y Dart.


## 1. Constructores frente a Métodos Tradicionales

Cuando aprendemos Programación Orientada a Objetos (POO), solemos imaginar una **clase** como el plano arquitectónico de una casa, y un **objeto** como la casa ya construida a partir de ese plano. Para que esa casa exista y luego pueda usarse, necesitamos dos herramientas fundamentales dentro del código: los **métodos constructores** y los **métodos tradicionales**.


### ¿Qué es un Método Constructor?
El constructor es un bloque de código especial cuya única misión es **dar vida al objeto** en la memoria del computador e inicializar sus valores básicos (como el color de la casa o el número de puertas) justo en el instante en que se crea. 

* **Cuándo se ejecuta:** Automáticamente una sola vez, al momento de instanciar (crear) el objeto.
* **Nombre:** Siempre lleva exactamente el mismo nombre de la clase.
* **Retorno:** Nunca devuelve ningún tipo de dato (ni siquiera `void`).