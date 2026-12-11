# Problema: A nota final de um estudante é calculada a partir de três notas atribuídas respectivamente 
# a um trabalho de laboratório, uma avaliação semestral e um exame final.
#
# A média das três notas obedece aos seguintes pesos:
#
# - Trabalho de Laboratório: Peso 2
# - Avaliação semestral: Peso 3
# - Exame final: Peso 5
#
# Faça um programa que receba as três notas, calcule e mostre a média
# ponderada e o conceito correspondente:
#
# - Média ponderada de 8.0 a 10.0: Conceito A
# - Média ponderada de 7.0 a 7.9: Conceito B
# - Média ponderada de 6.0 a 6.9: Conceito C
# - Média ponderada de 5.0 a 5.9: Conceito D
# - Média ponderada de 0.0 a 4.9: Conceito E

peso_laboratorio = 2
peso_avaliacao = 3
peso_exame = 5
nota01 = float(input("Digite a nota 1 >> "))
nota02 = float(input("Digite a nota 2 >> "))
nota03 = float(input("Digite a nota 3 >> "))
media_ponderada = (nota01 * peso_laboratorio + nota02 * peso_avaliacao + nota03 * peso_exame) / (peso_laboratorio + peso_avaliacao + peso_exame)
if(media_ponderada >= 8 and media_ponderada <= 10):
    print("Conceito A")
elif(media_ponderada >= 7 and media_ponderada <= 7.9):
    print("Conceito B")
elif(media_ponderada >= 6 and media_ponderada <= 6.9):
    print("Conceito C") 
elif(media_ponderada >= 5 and media_ponderada >= 5.9):
    print("Conceito D")
elif(media_ponderada >= 0 and media_ponderada <= 4.9):
    print("Conceito E")
