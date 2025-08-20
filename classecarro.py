class Carro:
    def __init__(self,nome ,marca ,modelo ,cor):
        self.nome = nome
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
    def acelerar(self):
        print(f"O {self.modelo} {self.cor} da {self.marca} de {self.nome} está acelerando.")
    def desacelerar(self):
        print(f"O {self.modelo} {self.cor} da {self.marca} de {self.nome} está desacelerando.")
    def buzinar(self):
        print(f"O {self.modelo} {self.cor} da {self.marca} de {self.nome} está buzinando 'pipipipipi!!!'.")


    