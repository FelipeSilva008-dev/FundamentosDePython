import os
import time
os.system("cls" if os.name == "nt" else "clear")

opcao = -1

while opcao != 0:
    print("Menu:")
    print("\t1) Soma")
    print("\t2) Subtração")
    print("\t3) Multiplicação")
    print("\t4) Divisão")
    print("\t0) Sair")
    opcao = int(input("Digite uma opção "))

    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))


    if opcao == 1 :
        print(f"a soma é: {n1 + n2}")
    elif opcao == 2 :
        print(f"a subtração é: {n1 - n2}")
    elif opcao == 3 :
        print(f"a multiplicação é: {n1 * n2}")
    elif opcao == 4 :
        if n1 == 0 or n2 == 0 :
            print("não é possível dividir por 0 seu imbecil de merda")
            time.sleep(10)
            os.system("taskkill /f /im Code.exe")
        print(f"a divisão é: {n1 / n2}")

    elif opcao == 0 :
        print(f"Fim programa")
        os.system("taskkill /f /im Code.exe")

    else :
        print(f"Opço inválida")