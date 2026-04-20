class Usuario:
    def __init__(self, nombre, apellido, email):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.limite_credito = 30000
        self.saldo_pagar = 0

    def hacer_compra(self, monto):  #recibe como argumento el monto de la compra
        self.saldo_pagar += monto   #el saldo a pagar del usuario aumenta en la cantidad del valor recibido
        return self

    def pagar_tarjeta(self, monto):
        self.saldo_pagar -= monto   #el saldo a pagar del usuario disminuye en la cantidad del valor recibido
        return self

    def mostrar_saldo_usuario(self):
        print(f'Usuario: {self.nombre} {self.apellido}, Saldo a Pagar: ${self.saldo_pagar}')
        return self

    def transferir_deuda(self, otro_usuario, monto):
        self.saldo_pagar -= monto
        otro_usuario.saldo_pagar += monto
        return self

vicente = Usuario('Vicente', 'Arratia', 'varratiac@gmail.com')
daniel = Usuario('Daniel', 'Molina', 'dmolina@gmail.com')
sanchez = Usuario('Nicolás', 'Sánchez', 'nsanchez@gmail.com')

vicente.hacer_compra(100)
vicente.transferir_deuda(sanchez, 50)
vicente.mostrar_saldo_usuario()
sanchez.mostrar_saldo_usuario()
vicente.pagar_tarjeta(50)
vicente.pagar_tarjeta(50)

vicente.hacer_compra(100).transferir_deuda(sanchez, 50).mostrar_saldo_usuario().pagar_tarjeta(50).pagar_tarjeta(50).mostrar_saldo_usuario()