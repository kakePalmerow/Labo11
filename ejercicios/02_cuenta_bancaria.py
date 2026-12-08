class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

Cuenta_Pedro = CuentaBancaria("Pedro", 34)
Cuenta_Juan = CuentaBancaria("Juan", 88)

print(Cuenta_Pedro.saldo)
print(Cuenta_Juan.saldo)

Cuenta_Pedro.saldo += 5

print(Cuenta_Pedro.saldo)
print(Cuenta_Juan.saldo)

