listaespera = []
while True:
    print("\nMENU DE ESPERA")
    print("1 - Adicionar cliente")
    print("2 - Chamar próximo cliente")
    print("3 - Desistência")
    print("4 - Mostrar fila")
    print("5 - Fechar restaurante")

    escolha = int(input("Escolha uma opção: "))

    if escolha == 1:
        nome = input("Nome do cliente: ")

        if nome in listaespera:
            print("Esse cliente já está na fila de espera")
        else:
            listaespera.append(nome)
            print(nome, "foi adicionado à fila de espera.")

    elif escolha == 2:
        if len(listaespera) == 0:
            print("Não há ninguém esperando na fila.")
        else:
            cliente = listaespera.pop(0)
            print("Chamando:", cliente)

    elif escolha == 3:
        nome = input("Desistência: ")

        if nome in listaespera:
            listaespera.remove(nome)
            print(nome, "foi removido da fila de espera.")
        else:
            print("Cliente não encontrado na fila de espera.")

    elif escolha == 4:
        if len(listaespera) == 0:
            print("Não há ninguém na espera.")
        else:
            print("\nFila de espera:")
            for posicao in range(len(listaespera)):
                print(posicao + 1, "-", listaespera[posicao])

    elif escolha == 5:
        print("\nRestaurante fechado!")

        print("Clientes restantes na fila:", len(listaespera))

        if len(listaespera) > 0:
            print("\nClientes que ficaram sem atendimento:")
            for i in range(len(listaespera)):
                print(f"{i+1} - {listaespera[i]}")
        else:
            print("Todos os clientes foram atendidos.")

        break
        



      
      
      


    

