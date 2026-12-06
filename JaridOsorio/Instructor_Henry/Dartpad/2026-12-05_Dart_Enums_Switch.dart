// ==========================================
// Enumeraciones y Control de Estados en Dart
// ==========================================

enum EstadoCita { pendiente, confirmada, completada, cancelada }

void main() {
  EstadoCita actual = EstadoCita.confirmada;
  print("Descripción: ${obtenerMensajeEstado(actual)}");
}

String obtenerMensajeEstado(EstadoCita estado) {
  switch (estado) {
    case EstadoCita.pendiente:
      return "En espera de confirmación.";
    case EstadoCita.confirmada:
      return "Cita confirmada y agendada en calendario.";
    case EstadoCita.completada:
      return "Servicio finalizado con éxito.";
    case EstadoCita.cancelada:
      return "La reserva fue cancelada.";
  }
}
