import os
from classecarro import Carro as c
limpa = lambda : os.system('cls' if os.name == 'nt' else 'clear') 
def registrar():
    while True:
        limpa()
        print((len("REGISTRADOR")*2)*"-")
        print("   REGISTRADOR")
        print((len("REGISTRADOR")*2)*"-")
        usuario = input("digite seu nome('sair' para encerrar): ").lower()
        if usuario.lower() in ["s","sair"]:
            break
        cor = input("Digite a cor do seu carro: ").lower()
        marca = input("digite a marca do seu carro: ").lower()
        modelo = input("digite o modelo do seu carro: ").lower()
        limpa()
        return usuario, c(usuario,marca,modelo,cor)
if __name__ == "__main__":
   registrar()
   