# ==========================================
# Filtrado y Ordenamiento de Objetos en Python
# ==========================================

class Cita:
    def __init__(self, cliente, hora, duracion_min):
        self.cliente = cliente
        self.hora = hora
        self.duracion_min = duracion_min

    def __repr__(self):
        return f"Cita({self.hora} - {self.cliente}, {self.duracion_min}m)"


citas = [
    Cita("Andrés", "14:00", 30),
    Cita("Mateo", "09:30", 45),
    Cita("Luis", "11:00", 30),
]

citas_ordenadas = sorted(citas, key=lambda c: c.hora)
citas_largas = [c for c in citas_ordenadas if c.duracion_min > 30]

print("Agenda ordenada:", citas_ordenadas)
print("Citas mayores a 30 min:", citas_largas)
