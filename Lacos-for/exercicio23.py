# 23) Faça um programa que imprima na tela a tabuada de um número qualquer escolhido
# pelo usuário.

n = int(input("Digite um número: "))

for x in range(1, 11):
    print(f"{n} x {x} = {n * x}")