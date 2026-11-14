# 10) Elabore um programa para cálculo de preços de produtos que solicite o preço de
# compra do produto e o percentual a ser aplicado em cima desse valor para a venda.
# Calcule e exiba o preço de venda do produto. Se o percentual a ser aplicado for
# inferior a 50%, exiba uma mensagem informando ao usuário que o produto será
# vendido com uma margem muito pequena de lucro.


print("")
print("")
print("********************************************")
print("********************************************")
print("          Programa Percentual de compra          ")
print("            Versão 1.0         ")
print("********************************************")
print("********************************************")
print("")
print("")


precoComp = float(input("Digite o valor da compra em reais: "))
percentual = float(input("Digite o percentual aplicado na compra: "))

print(f"O preço da venda é {precoComp * (1 + percentual/100)}")

if percentual < 50:
    print("A margem de lucro dessa venda é muito baixa")