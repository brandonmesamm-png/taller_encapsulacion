Taller de Encapsulación

Evidencia GA1-220501093-04-AA1-EV04 — Fundamentos de Python: Clases, Objetos y Encapsulación.

Descripción

Implementación de la clase CuentaBancaria aplicando encapsulación: atributos privados y @property para controlar el acceso y la modificación de esos atributos.

Diseño
Atributos privados _titular y _saldo.
Propiedad titular de solo lectura (sin setter → intentar reasignarla lanza AttributeError).
Propiedad saldo con getter y setter; el setter valida que el nuevo valor no sea negativo, lanzando ValueError("El saldo no puede ser negativo") en caso contrario.
depositar(cantidad) y retirar(cantidad) devuelven True/False según si la operación fue válida, en vez de lanzar excepciones — así quien use la clase decide cómo reaccionar ante un intento inválido.
Cómo ejecutar

Requiere Python 3.10+.

bash
python taller_encapsulacion.py
Ejemplo de ejecución
Prueba 2: titular es de solo lectura
==================================================
Error esperado -> No se puede modificar el titular: property 'titular' of 'CuentaBancaria' object has no setter

Prueba 3: saldo no puede ser negativo
==================================================
Error esperado -> El saldo no puede ser negativo

Prueba 4: depositar()
==================================================
Depósito de $50000: True
Depósito de -$1000 (inválido): False
Cuenta de Ana Torres - Saldo: $150,000.00

Prueba 5: retirar()
==================================================
Retiro de $30000: True
Retiro de $999999 (fondos insuficientes): False
Reflexión

La diferencia frente al taller anterior es clara: antes, cualquier código externo podía modificar saldo sin restricción. Aquí, la validación vive dentro del setter, por lo que es imposible dejar la cuenta en un estado inválido sin importar desde dónde se llame. Eso es encapsulación real: no es ocultar por ocultar, es proteger una regla de negocio (el saldo nunca puede ser negativo) en un único punto del código.