import random 

receitas = {
    "Macarronada": ["macarrão","molho de tomate", "queijo"],
    "Arroz de forno": ["arroz","bacon","queijo"],
    "Sopa": ["cenoura","couve","macarrão"],
    "Tapioca": ["leite condensado","coco ralado"],
    "Omelete": ["ovo","lemon peper"],
}

#Função - sortear os pratos conforme o numero de dias
def sortear_cardapio(dias):
    return random.sample(list(receitas), dias)

def salvar(cardapio):
        with open("semana.txt", "w", encoding="utf-8") as arquivo:
             arquivo.write("CARDAPIO DA SEMANA\n")

             for pratos in cardapio:
                arquivo.write(f"Prato: {pratos} \n")

try:
    dias_inseridos = int(input("Quantos das vamos planejar? "))

    cardapio = sortear_cardapio(dias_inseridos)
    salvar(cardapio)

except ValueError:
    print("xiiii deu errado neguinho")