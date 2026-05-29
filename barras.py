import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Configuração inicial e carregamento dos dados
sns.set_theme(style="whitegrid")
df = pd.read_csv('entregas_logistica.csv')

# 2. Gerando os gráficos
plt.figure(figsize=(15, 5))

# Barra 1: Percentual de Atraso por Clima
plt.subplot(1, 3, 1)
sns.barplot(data=df, x='clima', y='atraso', errorbar=None, palette='viridis')
plt.title('Taxa de Atraso por Clima')
plt.ylabel('Taxa de Atraso (0 a 1)')
plt.xticks(rotation=45)

# Barra 2: Percentual de Atraso por Transporte
plt.subplot(1, 3, 2)
sns.barplot(data=df, x='tipo_transporte', y='atraso', errorbar=None, palette='magma')
plt.title('Taxa de Atraso por Veículo')
plt.ylabel('Taxa de Atraso (0 a 1)')

# Barra 3: Distância Média por Transporte
plt.subplot(1, 3, 3)
sns.barplot(data=df, x='tipo_transporte', y='distancia_km', errorbar=None, palette='rocket')
plt.title('Distância Média por Veículo')
plt.ylabel('Distância Média (km)')

plt.tight_layout()
plt.show()