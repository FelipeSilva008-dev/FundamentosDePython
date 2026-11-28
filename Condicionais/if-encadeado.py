#   print("")
print("")
print("|********************************************|")
print("|********************************************|")
print("|          Programa Viagem                   |")
print("|              Ao Parque                     |")
print("|********************************************|")
print("|********************************************|")
print("")
print("")

print("Menu:")
print("\t1) Carro Próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Onibus")
print("\t5) Skate")
opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você escolheu ir com o Carro Próprio")
elif opcao == 2:
    print("Você escolheu ir de Uber")
elif opcao == 3:
    print("Você escolheu ir de Carona")
elif opcao == 4:
    print("Você escolheu ir de Onibus")
elif opcao == 5:
    print("Você escolheu ir de Skate")
else :
    print("Opção invalida")