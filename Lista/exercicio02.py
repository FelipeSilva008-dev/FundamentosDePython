# Peça ao usuário 4 números, guarde numa lista e mostre a soma

# n1 = int(input("Digite um número "))
# n2 = int(input("Digite um número "))
# n3 = int(input("Digite um número "))
# n4 = int(input("Digite um número "))

# numeros = [n1, n2, n3, n4]

# soma = n1 + n2 + n3 + n4

# print(numeros)
# print(f"soma igual: {soma}")


numeros = []

for i in range(4):
    n = int(input("Digite um numero: "))
    numeros.append(n)

print("A lista:", numeros)

print("A soma dos números é: ", sum(numeros))