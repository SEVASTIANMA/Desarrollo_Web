public void verificarAprobacion() {
        if (this.notaFinal >= 3.0) {
            System.out.println(this.nombre + " ha aprobado la materia.");
        } else {
            System.out.println(this.nombre + " debe presentar recuperación.");
        }
    }

public Estudiante(String nombreInicial, double notaInicial) {
        this.nombre = nombreInicial;
        this.notaFinal = notaInicial;
    }