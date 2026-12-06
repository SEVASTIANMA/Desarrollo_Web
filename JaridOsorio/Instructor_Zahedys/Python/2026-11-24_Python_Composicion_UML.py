# ==========================================
# Implementación de Composición UML en Python
# ==========================================

class HorarioDia:
    def __init__(self, dia, hora_inicio, hora_fin):
        self.dia = dia
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin

    def resumen(self):
        return f"{self.dia}: {self.hora_inicio} - {self.hora_fin}"


class AgendaSemanal:
    def __init__(self, propietario):
        self.propietario = propietario
        self._bloques = []

    def agregar_bloque(self, dia, hora_inicio, hora_fin):
        # La instancia de HorarioDia nace y vive dentro de AgendaSemanal
        self._bloques.append(HorarioDia(dia, hora_inicio, hora_fin))

    def mostrar_agenda(self):
        print(f"--- AGENDA DE {self.propietario.upper()} ---")
        for bloque in self._bloques:
            print(f"• {bloque.resumen()}")


agenda = AgendaSemanal("Master Barber Guz")
agenda.agregar_bloque("Lunes", "08:00", "20:00")
agenda.agregar_bloque("Sábado", "07:00", "22:00")
agenda.mostrar_agenda()
