# 14) Faça um programa receba dois valores e imprima qual é o maior número digitado.

n1 = float(input("Digite o valor do primeiro número: "))
n2 = float(input("Digite o valor do segundo número: "))

# if n1 > n2 :
#     print(f"o valor {n1} é maior que {n2}")
# elif n2 > n1:
#     print(f"o valor {n2} é maior que {n1}")
# else:
#     print("os dois números são iguais")
    
print(f"o maior valor é {max(n1,n2)}")