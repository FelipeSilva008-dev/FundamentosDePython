#1. Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.

coordenadas = (2.5319, -44.2934)

latitude, longitude = coordenadas
#latitude = cidade[0]
#longitude = cidade[1]

print("Latitude:", latitude)
print("Longitude:", longitude)

coordenadas[0] = -22.222 #esse código vai dar erro por que a tupla é constante