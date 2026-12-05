# criar lista de frutas

frutas = ["maça", "banana", "morango", "uva", "melancia"]

print(frutas)
print(*frutas)
print(*frutas, sep=", 😁")

frutas.append("pera")

# incluir em qualquer lugar da lista
frutas.insert(3, "Manga")

# excluir item da lista
frutas.remove("banana")
frutas.pop(0)

# sort prioza as letras maisculas
frutas.sort(key=str.lower)


# Imprimir a qtd de itens daminha lista
print(len(frutas))
# print(f"A fruta de indice 2 é: {frutas[2]}")

itens_compra = ["arvore de natal", "bolinhas", "pisca pisca"]
