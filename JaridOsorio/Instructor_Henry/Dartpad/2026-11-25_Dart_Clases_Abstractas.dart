// ==========================================
// Clases Abstractas y Contratos en Dart
// ==========================================

void main() {
  Notificador correo = NotificadorCorreo();
  Notificador recordatorio = NotificadorCita();

  correo.enviar("Confirmación de entrega ADSO");
  recordatorio.enviar("Tu cita comienza en 30 minutos");
}

abstract class Notificador {
  void enviar(String mensaje);
}

class NotificadorCorreo implements Notificador {
  @override
  void enviar(String mensaje) {
    print("[EMAIL] Enviando: $mensaje");
  }
}

class NotificadorCita implements Notificador {
  @override
  void enviar(String mensaje) {
    print("[RECORDATORIO] Alerta: $mensaje");
  }
}
