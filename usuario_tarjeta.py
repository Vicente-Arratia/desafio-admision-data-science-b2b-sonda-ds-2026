from tarjeta_credito import TarjetaCredito

class Usuario:
    def __init__(self, nombre, apellido, email):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.tarjeta = TarjetaCredito(0, 30000, 0.20)

    def hacer_compra(self, monto):
        self.tarjeta.compra(monto)
        return self

    def pagar_tarjeta(self, monto):
        self.tarjeta.pago(monto)
        return self

    def mostrar_saldo_usuario(self):
        print(f'Usuario: {self.nombre} {self.apellido}, Saldo a Pagar: ${self.tarjeta.mostrar_info_tarjeta()}')
        return self

    def transferir_deuda(self, otro_usuario, monto):
        self.tarjeta.pago(monto)
        otro_usuario.tarjeta.compra(monto)
        return self