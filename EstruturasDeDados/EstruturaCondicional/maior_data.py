# Problema: Faça um programa que determine a data cronologicamente maior de duas datas fornecidas pelo usuário.
# Cada data deve ser fornecida por três valores inteiros, onde o primeiro representa o dia, o segundo o mês e o terceiro o ano.
# Calcule e mostre qual pessoa é mais velha ou se elas nasceram no mesmo dia, mês e ano.

data01 = int(input("Digite a data de nascimento da primeira pessoa ddmmyyyy >> "))
data02 = int(input("Digite a data de nascimento da segunda pessoa ddmmyyy >> "))
if(data01 < data02):
    print("A primeira pessoa é mais velha.")
elif(data02 < data01):
    print("A segunda pessoa é mais velha.")
elif(data01 == data02):
    print("As duas pessoas tem a mesma idade.")

 
