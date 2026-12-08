#Problema: Crie um programa que receba três números e mostre o maior.

valor_01 = float(input("Digite o primeiro valor >> "))
valor_02 = float(input("Digite o segundo valor >> "))
valor_03 = float(input("Digite o terceiro valor >> "))
if(valor_01 > valor_02 and valor_01 > valor_03):
    print("O primeiro valor {} é o maior valor".format(valor_01))
elif(valor_02 > valor_01 and valor_02 > valor_03):
    print("O segundo valor {} é o maior valor".format(valor_02))
else:
    print("O terceiro valor {} é o maior valor".format(valor_03))
