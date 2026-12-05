#1. Crie uma lista com 5 frutas. Adicione mais uma no final, remova a segunda e mostre a lista final.

frutas = ["maça",
          "banana",
          "manga",
          "acerola",
          "laranja"]

frutas.insert(3, "morango")
frutas.remove("banana")


print(frutas)