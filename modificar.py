import os
limpa = lambda : os.system('cls' if os.name == 'nt' else 'clear') 
def modificar(dict):
    while True:
        limpa()
        print("[",end='')
        for chave in dict.keys():
            print(f"{chave} ",end='')
        print("]")
        try:
            mudanca = input("de que pessoa você deseja mudar as informações? ").lower()
            print(f"modelo: {dict[mudanca].modelo} | cor: {dict[mudanca].cor} | marca: {dict[mudanca].marca}")
            while True:
                mud = input(f"o que você quer mudar(cor/modelo/marca)? ")
                match mud.lower():
                    case "cor":
                        dict[mudanca].cor = input("Nova cor: ")
                        break
                    case "modelo":
                        dict[mudanca].modelo = input("Novo modelo: ")
                        break
                    case "marca":
                        dict[mudanca].marca = input("Nova marca: ")
                        break
                    case _:
                        print("item não encontrado.")
                        continue
                
            print(f"cor: {dict[mudanca].cor} | modelo: {dict[mudanca].modelo} | marca: {dict[mudanca].marca}")
        except:
            print("ERRO!")
            continue
        break
            
if __name__ == "__main__":
    modificar()