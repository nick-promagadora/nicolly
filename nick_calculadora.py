while True:

    print("calculadora da ni")
    print("0 - sair")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - multiplicação")
    print("4 - Divisão")

    tentativa = 1
    operação = None
    while operação is None:
        try:b    v
            mensagem = "qual operação?"
            if tentativa > 1:
                mensagem = "digite uma das opções acima"
            operação = int(input(mensagem))
        except:
            pass
        tentativa = tentativa + 1

    if operação == 0:
        print("saindo ...")
        break
    if operação not in [1, 2, 3, 4]:
       print("opção invalida!")
       continue

    numero1 = float(input("numero 1: "))
    numero2 = float(input("numero 2: "))

    if operação == 1:
        print("A soma de", numero1, "e" , numero2, "é:", numero1+numero2)
    elif operação == 2:
        print("A subtração de", numero1, "e" , numero2, "é:", numero1-numero2)
    elif operação == 3:
        print("A multiplicacão de", numero1, "e" , numero2, "é:", numero1*numero2)
    elif operação == 4:
        if numero2 == 0:
            print("a divisão do  numero1 e numero2 não é possivel")
        else:
            print("A divisão de", numero1, "e" , numero2, "é:", numero1/numero2)
    else:
        print("opção invalida")
    
    


