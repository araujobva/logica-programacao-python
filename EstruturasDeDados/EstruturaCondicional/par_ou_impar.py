#Problema: Faça um programa que receba um valor inteiro, mostre se esse valor é par ou ímpar.

valor = float(input("Digite um valor >> "))
resto = valor % 2
if(resto == 0):
    print("O valor digitado é par.")
else:
    print("O valor digitado é ímpar.")
