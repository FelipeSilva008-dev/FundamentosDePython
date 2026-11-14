#operadores lógicos
#and - ambas as expressões devem retornar verdadeiras 
#or - basta apenas uma expressãoretornar verdadeira
#not - inverte o resultado da expressão lógica

idade = 18
ingresso = input("Você tem ingresso? s/n ")

#conjugar com operador
if idade >= 18 and ingresso == "s":
    print("Seja bem-vindo à festa 😊 ")
else:
    print("Você não pode entrar na festa")