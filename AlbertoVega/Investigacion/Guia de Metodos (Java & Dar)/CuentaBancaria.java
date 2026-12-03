public class CuentaBancaria {
    private double saldo;
}

public CuentaBancaria(double depositoInicial) {
        this.saldo = depositoInicial;
    }

private boolean validarFondos(double monto) {
        return monto > 0 && this.saldo >= monto;
    }