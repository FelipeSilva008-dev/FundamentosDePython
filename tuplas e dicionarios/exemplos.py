
#Tuplas

lista = [1, 2, 3]

tuplas = ()
data_nascimento = (5,  5, 2010)
print(data_nascimento)

dia, mes, ano = data_nascimento


#Dicionário


aluno = {"nome": "Thiago", "Idade": 33, "nota": 10}
print(aluno.items())

alunos = [ 
          {"nome": "Thiago", "Idade": 33, "nota": 10},
          {"nome": "Kenan", "Idade": 32, "nota": 9.9},
          {"nome": "Joui", "Idade": 28, "nota": 9.8}        
         ]


for chave, valor in aluno.items() :
    print(chave, "->", valor)

for valor in aluno:
    print(valor("nome"))