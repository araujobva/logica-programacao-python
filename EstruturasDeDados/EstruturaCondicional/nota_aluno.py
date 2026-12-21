# Problema: Faça um programa que receba três notas de um aluno,
# calcule e mostre a média aritmética e a mensagem que segue abaixo.
#
# 0,0 a 2,9 - Reprovado
# 3,0 a 6,9 - Exame
# 7,0 a 10,0 - Aprovado

nota01 = float(input("Digite a primeira nota >> "))
nota02 = float(input("Digite a segunda nota >> "))
nota03 = float(input("Digite a terceira nota >> "))
media = (nota01 + nota02 + nota03) / 3
if(media >= 0 and media <= 2.9):
    print("Reprovado")
elif(media >= 3 and media <= 6.9):
    print("Exame")
elif(media >= 7 and media <= 10):
    print("Aprovado")
