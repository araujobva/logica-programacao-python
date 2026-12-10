# Problema:
# Faça um programa que mostre o menu de opções a seguir, receba a opção do usuário e os dados necessários para
# executar cada operação, e mostre o resultado na tela.
#
# Menu de opções:
# 1 - Somar dois números.
# 2 - Raiz quadrada de um número.

import math

print(" --- Menu --- ")
op = float(input("1 - Soma 2 valores.\n2 - Calcula a raiz quadrada de um número.\n>>> "))
match op:
    case 1:
        valor_01 = float(input("Digite o primeiro valor >> "))
        valor_02 = float(input("Digite o segundo valor >> "))
        print("A soma dos 2 valores é {}".format(valor_01 + valor_02))
    case 2:
        valor = float(input("Digite o valor para ser calculado sua raiz quadrada >> "))
        raiz = math.sqrt(valor)
        print("A raiz quadrada do valor {} é de ".format(raiz))
    case _:
        print("ERRO! Opção inválida!")



