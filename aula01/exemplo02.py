import pandas as pd

#import install openpyxl para rodar o excel

df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

#print('\nMaior Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].max())

print('\nMenor Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nMedia Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].mean())

print('\nSoma do Faturamento')
print(df_vendas['Faturamento Total (R$)'].sum())

print('\nProdutos com faturamento acima da média')


