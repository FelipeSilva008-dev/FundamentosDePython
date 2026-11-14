# 21) Faça um programa que receba 15 números inteiros e imprima na tela
# a somatória dos 15 números.
soma = 0

for x in range (15):
    n = int(input("digite o número: "))
    soma += n
    
print(f"a somatória dos 15 números é {soma}")
