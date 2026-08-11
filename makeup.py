import statistics
from collections import Counter
import matplotlib.pyplot as plt



produtos= [
     "Batom", "Base", "Rímel", "Blush", "Batom",
    "Base", "Corretivo", "Rímel", "Blush", "Batom",
    "Base", "Corretivo", "Rímel", "Blush", "Batom",
    "Base", "Corretivo", "Rímel", "Blush", "Batom",
    "Base", "Corretivo", "Rímel", "Blush", "Batom",
    "Base", "Corretivo", "Rímel", "Blush", "Batom"
]

precos= [
    25, 48, 35, 32, 28,
    55, 30, 38, 35, 30,
    48, 28, 40, 42, 25,
    60, 32, 35, 38, 30,
    52, 30, 40, 35, 28,
    55, 32, 38, 42, 30
]

for i in range (30):
    print(f'{i+1}. {produtos[i]} - R${precos[i]:.2f}')

media= statistics.mean(precos)
mediana= statistics.median(precos)
moda= statistics.mode(precos)

amplitude= max(precos)-min(precos)

desvio_padrao= statistics.stdev(precos)


print(f'\nMédia: R${media:.2f}')
print(f'Mediana: R${mediana:.2f}')
print(f'Moda: R${moda:.2f}')
print(f'Amplitude: R${amplitude:.2f}')
print(f'Desvio Padrão: R${desvio_padrao:.2f}')

frequencia= Counter(produtos)

print(f'\nFrequência de Pordutos:')

for produto, quantidade in frequencia.items():
    percentual= (quantidade / len(produtos)) *100
    print(f'{produto}: {quantidade} ({percentual:.2f}%)')

acumulada=0

print(f'\n Tabela de Frequência:')
for produto, quantidade in frequencia.items():
   relativa= (quantidade/ len(produtos)) *100
   acumulada+=quantidade

   print(f' {produto}: {quantidade} ({relativa:.2f}%) - Acumulada: {acumulada}')

tipos=list(frequencia.keys())
quantidades=list(frequencia.values())

plt.bar(tipos, quantidades)
plt.title('Distribuição de tipos de Maquiagem')
plt.xlabel('Tipo de Maquiagem')
plt.ylabel('Quantidade')
plt.show()

plt.hist(precos, bins=10, edgecolor='black')
plt.title('Distribuição de Preços de Maquiagem')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()
