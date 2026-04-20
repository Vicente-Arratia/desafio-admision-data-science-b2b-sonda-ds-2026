class TarjetaCredito:
    #Incluye en este método valores por default
    def __init__(self, saldo_pagar, limite_credito, intereses):
        self.saldo_pagar = saldo_pagar
        self.limite_credito = limite_credito
        self.intereses = intereses

    def compra(self, monto):
        # if self.saldo_pagar + monto > self.limite_credito:
        #     print("Compra rechazada: excede el límite de crédito.")
        # else:
        self.saldo_pagar += monto
        return self

    def pago(self, monto):
        self.saldo_pagar -= monto
        return self
    
    def mostrar_info_tarjeta(self):
        print(f'Saldo a Pagar: ${self.saldo_pagar}')
        print(f'Límite de Crédito: ${self.limite_credito}')
        print(f'Intereses: {self.intereses}')

    def cobrar_interes(self):
        self.saldo_pagar += self.saldo_pagar * self.intereses
        return self

tarjeta1 = TarjetaCredito(0, 5000, 0.15)
tarjeta2 = TarjetaCredito(0, 10000, 0.10)
tarjeta3 = TarjetaCredito(0, 20000, 0.05)

tarjeta1.compra(1000).compra(2000).pago(500).cobrar_interes().mostrar_info_tarjeta()
tarjeta2.compra(3000).compra(4000).compra(100).pago(1000).pago(2000).cobrar_interes().mostrar_info_tarjeta()
tarjeta3.compra(10000).compra(10000).compra(10000).compra(10000).compra(10000).mostrar_info_tarjeta()