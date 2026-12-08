#Adicionar informações basicas

#numero1 = input("Digite o primeiro numero:")
#numero2 = input("Digite o segundo numero:")

#resultado = int(numero1) + int(numero2)

#print("A soma de", numero1, "+", numero2, "é igual a", resultado)

#numero1 = input("Digite o primeiro numero:")
#numero2 = input("Digite o segundo numero:")

#resultado = int(numero1) - int(numero2)

#print("A subtração de", numero1, "-", numero2, "é igual a", resultado)

#numero1 = input("Digite o primeiro numero:")
#numero2 = input("Digite o segundo numero:")

#resultado = int(numero1) * int(numero2)

#print("A multiplicação de", numero1, "*", numero2, "é igual a", resultado)

#numero1 = input("Digite o primeiro numero:")
#numero2 = input("Digite o segundo numero:")

#resultado = int(numero1) / int(numero2)

#print("A Divisão de", numero1, "/", numero2, "é igual a", resultado)

#Condicionais -  If / Else

#idade = input ("Digite sua idade:")

#if int(idade) >= 18:
#    print("Você é maior de idade")
#else:
#    print("Você é menor de idade")

#Condicionais - Elif

#idade = input("Digite sua idade")

#if int(idade) <= 12:
#    print("Você é criança")
#elif int(idade) <= 17:
#    print("Você é adolescente")   #Elif antes do Else#
#else:
#    print("Você é adulto")

#Laços de repetição -  Antes correção {

# while True:
#     print("Calculadora ativa")

#     operacao = input ("Qual operação deseja realizar?")

#     if operacao == "Adição":
#         numero1 =  input("Adicione o primeiro numero:")
#         numero2 =  input("Adicione o segundo numero:")

#         resultado = int(numero1) + int(numero2)

#         print("Resultado:", resultado)
#     elif operacao == "Subtração":
#         numero1 =  input("Adicione o primeiro numero:")
#         numero2 =  input("Adicione o segundo numero:")

#         resultado = int(numero1) - int(numero2)

#         print("Resultado:", resultado)
#     elif operacao == "Multiplicação":
#         numero1 =  input("Adicione o primeiro numero:")
#         numero2 =  input("Adicione o segundo numero:")

#         resultado = int(numero1) * int(numero2)

#         print("Resultado:", resultado)
#     elif operacao == "Divisão":
#         numero1 =  input("Adicione o primeiro numero:")
#         numero2 =  input("Adicione o segundo numero:")

#         resultado = int(numero1) / int(numero2)

#         print"Resultado:", resultado)
#     else:
#         print("Operação invalida")
    
#     opcao = input ("Deseja sair? s/n")

#     if opcao == "s":
#         print("Programa encerrado")
#         break


#Exercício - Conversão de tipos e números decimais
# while True:
#     print("Calculadora Python")
#     print("1 - Adição")
#     print("2 - Subtração")
#     print("3 - Multiplicação")
#     print("4 - Divisão")
#     print("0 - Sair")

#     operacao = input("Escolha a operação desejada: ")

#     if operacao == "1":
#         numero1 = float(input("Digite o primeiro número: "))
#         numero2 = float(input("Digite o segundo número: "))

#         resultado = numero1 + numero2

#         print("Resultado:", resultado)
#     elif operacao == "2":
#         numero1 = float(input("Digite o primeiro número: "))
#         numero2 = float(input("Digite o segundo número: "))

#         resultado = numero1 - numero2

#         print("Resultado:", resultado)
#     elif operacao == "3":
#         numero1 = float(input("Digite o primeiro número: "))
#         numero2 = float(input("Digite o segundo número: "))

#         resultado = numero1 * numero2

#         print("Resultado:", resultado)
#     elif operacao == "4":
#         numero1 = float(input("Digite o primeiro número: "))
#         numero2 = float(input("Digite o segundo número: "))

#         resultado = numero1 / numero2

#         print("Resultado:", resultado)
#     elif operacao == "0":
#         print("Programa encerrado")
#         break
#     else:
#         print("Operação inválida")

#Exericio Divisão por zero
while True:
    print("Calculadora Python")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")

    operacao = input("Escolha a operação desejada: ")

    if operacao == "1":
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))

        resultado = numero1 + numero2

        print("Resultado:", resultado)
    elif operacao == "2":
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))

        resultado = numero1 - numero2

        print("Resultado:", resultado)
    elif operacao == "3":
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))

        resultado = numero1 * numero2

        print("Resultado:", resultado)
    elif operacao == "4":
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
        if numero2 == 0:
            print("Erro: Divisão por zero não é permitida.")
            continue

        resultado = numero1 / numero2

        print("Resultado:", resultado)
    elif operacao == "0":
        print("Programa encerrado")
        break
    else:
        print("Operação inválida")        