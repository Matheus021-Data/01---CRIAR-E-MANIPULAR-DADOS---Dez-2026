import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]
#Converte as Series
serie_estoque = pd.Series(estoque)
print(serie_estoque)

#consulta a quantidade disponível do 8º produto
print(serie_estoque[7])

#Exibir a quantidades de esoque que ocupam o indice 20 até 30
print(serie_estoque[20:31])

#Consulte as quantidades dos produtos na posição 3,7 e 15
print(serie_estoque[[3,7,15]])

#Acrescente 10 unidades ao estoque
adicionar_estoque = serie_estoque + 10
print(adicionar_estoque)

#Calcule a redução de 5 unidades em c/ posição
reducao_estoque = serie_estoque - 5
print(reducao_estoque)

#exibir somente estoque maior que 50
print(serie_estoque[serie_estoque > 50])

#Identifique os produtos que possuem exatamente 30
print(serie_estoque[serie_estoque == 30])