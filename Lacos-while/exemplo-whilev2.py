#limpa o terminal com python
import os
os.system("cls" if os.name == "nt" else "clear")

opcao = -1

print("")
print("|********************************************|")
print("|********************************************|")
print("|          Programa Exemplo                  |")
print("|                While                       |")
print("|********************************************|")
print("|********************************************|")
print("")
print("")

while opcao != 0:
    print("Menu:")
    print("\t1) Opção 1")
    print("\t2) Opção 2")
    print("\t3) Opção 3")
    print("\t4) Opção 4")
    print("\t0) Sair")
    opcao = int(input("Digite uma opção "))


    if opcao == 1 :
        print(f"a opção escolhida é: {opcao}")
    elif opcao == 2 :
        print(f"a opção escolhida é: {opcao}")
    elif opcao == 3 :
        print(f"a opção escolhida é: {opcao}")
    elif opcao == 4 :
        print(f"a opção escolhida é: {opcao}")
    elif opcao == 0 :
        print(f"Fim programa")
        import os
        os.system("taskkill /f /im Code.exe")

    else :
        print(f"Opço inválida")