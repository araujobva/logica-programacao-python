#Problema: Faça um programa que receba dois número e mostre o maior.

numero_01 = float(input("Digite o primeiro valor >> "))
numero_02 = float(input("Digite o segundo valor >> "))
if(numero_01 > numero_02):
    print("O valor {} é maior que o valor {}".format(numero_01, numero_02))
else:
    print("O valor {} é maior que o valor {}".format(numero_02, numero_01))
