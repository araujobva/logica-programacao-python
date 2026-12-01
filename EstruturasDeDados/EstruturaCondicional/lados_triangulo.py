# Problema: Dados três valores X, Y e Z, verificar se eles podem ser os comprimentos
# dos lados de um triângulo e, se forem, verificar se é um triângulo equilátero,
# isósceles ou escaleno.
#
# Se eles não formarem um triângulo, escreva uma mensagem. Considerar que:
# - O comprimento de cada lado de um triângulo é menor que a soma dos outros dois lados.
# - Chama-se triângulo equilátero o triângulo que tem três lados iguais.
# - Chama-se triângulo isósceles o triângulo que tem o comprimento de dois lados iguais.
# - Chama-se triângulo escaleno o triângulo que tem os três lados diferentes.

x = float(input("Digite o valor X do triângulo >> "))
y = float(input("Digite o valor Y do triângulo >> "))
z = float(input("Digite o valor Z do triângulo >> "))
if((x + y) > z and (x + z) > y and (z + y) > x):
    if(x == y and x == z and z == y):
        print("É um triângulo equilátero")
    elif(x == y or x == z or y == z):
        print("É um triângulo isósceles")
    elif(x != y and x != z and z != y):
        print("É um triângulo escaleno")
else:
    print("Não é um triângulo")
