"taller de encapsulamiento"

class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self._titular = titular
        self._saldo = saldo

    # ---------------- Propiedad: titular (solo lectura) ----------------
    @property
    def titular(self):
        return self._titular

    # ---------------- Propiedad: saldo (lectura y escritura controlada) ----------------
    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, nuevo_saldo):
        if nuevo_saldo < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = nuevo_saldo

    # ---------------- Métodos de operación ----------------
    def depositar(self, cantidad):
        if cantidad <= 0:
            return False
        self._saldo += cantidad
        return True

    def retirar(self, cantidad):
        if cantidad <= 0 or cantidad > self._saldo:
            return False
        self._saldo -= cantidad
        return True

    def __str__(self):
        return f"Cuenta de {self._titular} - Saldo: ${self._saldo:,.2f}"



if __name__ == "__main__":
    print("=" * 50)
    print("Prueba 1: Creación de cuenta y lectura de propiedades")
    print("=" * 50)
    cuenta = CuentaBancaria("Ana Torres", 100000)
    print(cuenta)
    print(f"Titular: {cuenta.titular}")
    print(f"Saldo:   {cuenta.saldo}")

    print()
    print("=" * 50)
    print("Prueba 2: titular es de solo lectura")
    print("=" * 50)
    try:
        cuenta.titular = "Otro Nombre"
    except AttributeError as e:
        print(f"Error esperado -> No se puede modificar el titular: {e}")

    print()
    print("=" * 50)
    print("Prueba 3: saldo no puede ser negativo")
    print("=" * 50)
    try:
        cuenta.saldo = -5000
    except ValueError as e:
        print(f"Error esperado -> {e}")

    print()
    print("=" * 50)
    print("Prueba 4: depositar()")
    print("=" * 50)
    print("Depósito de $50000:", cuenta.depositar(50000))
    print("Depósito de -$1000 (inválido):", cuenta.depositar(-1000))
    print(cuenta)

    print()
    print("=" * 50)
    print("Prueba 5: retirar()")
    print("=" * 50)
    print("Retiro de $30000:", cuenta.retirar(30000))
    print("Retiro de $999999 (fondos insuficientes):", cuenta.retirar(999999))
    print(cuenta)

    print()
    print("=" * 50)
    print("Prueba 6: asignar saldo válido directamente vía propiedad")
    print("=" * 50)
    cuenta.saldo = 200000
    print(cuenta)