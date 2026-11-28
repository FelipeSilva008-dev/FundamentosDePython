#limpa o terminal com python
import os
os.system("cls" if os.name == "nt" else "clear")


print("")
print("")
print("|********************************************|")
print("|********************************************|")
print("|          Programa Reajuste                 |")
print("|               Python                       |")
print("|********************************************|")
print("|********************************************|")
print("")
print("")

#Criar um menu de opções
#escolhauma opção:
    # 1) soma total
    # 2) tabuada

print("Escolha uma opção: ")
print("\t 1) Soma Total")
print("\t 2) Tabuada")

opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você escolheu a opção 1")
    soma = 0

    for x in range (1, 3):    
        n = int(input("digite o número: "))
        soma += n
    
    print(f"a somatória dos números é {soma}")

else : 
    print("Você escolheu a opção 2")
    n = int(input("Digite um número: "))

    print(f"tabuada do {n}")
    print()

    for x in range(1, 11):
        print(f"{n} x {x} = {n * x}")