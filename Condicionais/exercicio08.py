# 8) Faça um programa que receba o nome, cargo e salário de um funcionário. Se o
# funcionário ganhar abaixo de 1000 reais, calcule o salário acrescido de 10%. Ao final
# exiba o nome, o cargo e o salário desse funcionário.

nome = input("Digite o nome do funcionário: ")
cargo = input("Digite o cargo do funcionário: ")
salario = float(input("Digite o salário do funcionário: "))

if salario <= 1000:
    acrescimo = salario + (salario*0.1)

    print(f"O salário atual de {nome} é {acrescimo}")
else:
    print("\n"
          f"nome: {nome}"
          f"cargo: {cargo}"
          f"salário: {salario:.2f}"
          )