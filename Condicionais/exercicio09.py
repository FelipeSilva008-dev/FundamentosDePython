# 9) Uma empresa decide dar aumento de 30% aos funcionários cujo salário é inferior a
# 500 reais. Escreva um programa que receba o salário de um funcionário e imprima o
# valor do salário reajustado ou uma mensagem caso o funcionário não tenha direito a
# aumento.

nome = input("Digite o nome do funcionário: ")
salario = float(input("Digite o salário do funcionário: "))

print("")
print("")
print("********************************************")
print("********************************************")
print("          Programa Reajuste          ")
print("            Versão 1.0         ")
print("********************************************")
print("********************************************")
print("")
print("")

if salario <= 500:
    acrescimo = salario + (salario*0.3)

    print(f"O salário reajustado de {nome} é {acrescimo}")
else:
    print("\n"
          f"nome: {nome}"
          f"salário: {salario}"
          )