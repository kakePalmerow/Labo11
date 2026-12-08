class Cuenta_bancaria:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False
    def retirar(self, monto):
        if self.saldo >= monto and monto > 0:
            self.saldo -= monto
            return True
        return False
    def consultar_saldo(self):
        return self.saldo

cuenta = Cuenta_bancaria(500)

print(cuenta.depositar(100)) #True
print(cuenta.retirar(200)) #True
print(cuenta.retirar(600)) #False

print(cuenta.consultar_saldo()) #400