// ==========================================
// Conversión de Objetos a Map y desde Map en Dart
// ==========================================

void main() {
  Cita citaOriginal = Cita(id: "C-01", cliente: "Carlos", hora: "10:30");
  Map<String, dynamic> mapa = citaOriginal.toMap();
  print("Serializado a Map: $mapa");

  Cita citaReconstruida = Cita.fromMap(mapa);
  print("Reconstruido: ${citaReconstruida.cliente} a las${citaReconstruida.hora}");
}

class Cita {
  final String id;
  final String cliente;
  final String hora;

  Cita({required this.id, required this.cliente, required this.hora});

  Map<String, dynamic> toMap() {
    return {'id': id, 'cliente': cliente, 'hora': hora};
  }

  factory Cita.fromMap(Map<String, dynamic> map) {
    return Cita(
      id: map['id'] ?? '',
      cliente: map['cliente'] ?? '',
      hora: map['hora'] ?? '',
    );
  }
}
