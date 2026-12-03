public class CuentaBancaria {
    private double saldo;
}

public CuentaBancaria(double depositoInicial) {
        this.saldo = depositoInicial;
    }

private boolean validarFondos(double monto) {
        return monto > 0 && this.saldo >= monto;
    }

public double retirarDinero(double monto) {
        if (validarFondos(monto)) {
            this.saldo = this.saldo - monto;
        }
        return this.saldo;
    }