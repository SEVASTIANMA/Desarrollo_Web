# ==========================================
# Encapsulamiento con @property en Python
# ==========================================

class ServicioBarberia:
    def __init__(self, nombre, duracion_min, precio):
        self.nombre = nombre
        self.duracion_min = duracion_min
        self.precio = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio del servicio debe ser mayor a cero.")
        self._precio = valor

    def __str__(self):
        return f"{self.nombre} ({self.duracion_min} min) - ${self.precio:,.0f}"


corte = ServicioBarberia("Corte clásico", 30, 18000)
print(corte)
