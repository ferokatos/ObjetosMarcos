import registrar,modificar,classecarro as c,excluir
dict = {}
while True:
    registrar.limpa()
    print(dict)
    opcoes = input("[1] registrar\n[2] modificar\n[3] excluir\n[4] sair\n[5] ações\n---> ")
    if opcoes == "4":
        break
    registrar.limpa()
    match opcoes:
        case '1':
            if not dict:
                print("nada foi feito ainda.")
            valores = registrar.registrar()
            dict[valores[0]] = valores[1]
        case '2':
            if not dict:
                print("nada foi feito ainda.")
            else:
                modificar.modificar(dict)
        case '3':
            if not dict:
              print("Nada foi adcionado ainda.")  
            else:
                print("[",end='')
                for i in dict.keys():
                    print(f"{i}, ",end='')
                print("]")
                chave = input("qual chave excluir: ").lower()
                dict = excluir.excluir(dict,chave)
        case '5':
            if not dict:
                print("nada foi feito ainda.")
            else:
                acao = input("[1] acelerar\n[2] desacelerar\n[3] buzinar\n---> ")
                match acao:
                    case '1':
                        while True:
                            try:
                                registrar.limpa()
                                print("[",end='')
                                for chave in dict.keys():
                                    print(f"{chave} ",end='')
                                print("]")
                                pessoa = input("digite a pessoa: ").lower()
                                if pessoa not in dict:
                                    print("não achamos essa pessoa")
                                else:
                                    dict[pessoa].acelerar()
                                    input()
                                    break
                            except:
                                print("ERRO!")
                                continue
                    case '2':
                        while True:
                            try:
                                registrar.limpa()
                                print("[",end='')
                                for chave in dict.keys():
                                    print(f"{chave} ",end='')
                                print("]")
                                pessoa = input("digite a pessoa: ").lower()
                                if pessoa not in dict:
                                    print("não achamos essa pessoa")
                                else:
                                    dict[pessoa].desacelerar()
                                    input()
                                    break
                            except:
                                print("ERRO!")
                                continue
                    case '3':
                        while True:
                            try:
                                registrar.limpa()
                                print("[",end='')
                                for chave in dict.keys():
                                    print(f"{chave} ",end='')
                                print("]")
                                pessoa = input("digite a pessoa: ").lower()
                                if pessoa not in dict:
                                    print("não achamos essa pessoa")
                                else:
                                    dict[pessoa].buzinar()
                                    input()
                                    break
                            except:
                                print("ERRO!")
                                continue
                    case _:
                        print("ERRO!")
                        continue
        case _:
            continue