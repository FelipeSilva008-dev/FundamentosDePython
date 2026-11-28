#24) Faça um programa que imprima na tela a tabuada de 1 a 10.

for n in range(1 ,11): 
    print(f"Tabuada do número {n}")

    for x in range(1, 11):
        print(f"{n} x {x} = {n * x}")