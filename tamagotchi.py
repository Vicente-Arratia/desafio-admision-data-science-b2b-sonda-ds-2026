class Persona:
    def __init__(self, nombre, apellido, tamagotchi):
        self.nombre = nombre
        self.apellido = apellido
        self.tamagotchi = tamagotchi
    
    def jugar_con_tamagotchi(self):
        self.tamagotchi.jugar()
        print(f'{self.nombre} está jugando con su tamagotchi {self.tamagotchi.nombre}.')
        return self

    def darle_comida(self):
        self.tamagotchi.comer()
        print(f'{self.nombre} le está dando comida a su tamagotchi {self.tamagotchi.nombre}.')
        return self
    
    def curarlo(self):
        self.tamagotchi.curar()
        print(f'{self.nombre} está curando a su tamagotchi.')
        return self

class Tamagotchi:
    def __init__(self, nombre, color):
        self.nombre = nombre
        self.color = color
        self.salud = 100
        self.felicidad = 100
        self.energia = 100
    
    def jugar(self):
        self.felicidad += 10
        self.salud -= 5
        return self
    
    def comer(self):
        self.felicidad += 5
        self.salud += 10
        return self
    
    def curar(self):
        self.salud += 20
        self.felicidad -=5
        return self
    
canela = Tamagotchi('Canela', 'Naranja')
vicente = Persona('Vicente', 'Arratia', canela)

vicente.darle_comida().curarlo().jugar_con_tamagotchi()