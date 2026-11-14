# solicite a temperatura para usuario. Se estiver abaixo de 16 graus, informe o usu[ario para pegar uma blusa. Ao final escreva dim do programa

temperatura = float(input("Informe a temperatura: "))

if temperatura <= 16:
    print("Pegue uma blusa para se proteger do frio!!")
else:
    print("hoje fará calor, não precisa se preocupar com a temperatura")
    
print("fim do programa")