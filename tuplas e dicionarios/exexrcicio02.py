produto = {"nome": "GTA6", "preço": 750, "estoque": 100}

produto["preço"] = round(produto["preço"] * 1.10)

produto[categoria] = "jogo"

print(produto)

for chave, valor in produto.items():
    print(chave, "->", valor)