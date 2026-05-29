import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Configuração inicial e carregamento dos dados
sns.set_theme(style="whitegrid")
df = pd.read_csv('entregas_logistica.csv')

# Criando a variável de variação (Tempo Real - Tempo Previsto)
df['variacao_tempo'] = df['tempo_real'] - df['tempo_previsto']

# 2. Gerando os gráficos
plt.figure(figsize=(12, 10))

# Histograma 1: Distância
plt.subplot(2, 2, 1)
sns.histplot(df['distancia_km'], kde=True, bins=30, color='skyblue')
plt.title('Distribuição da Distância (km)')

# Histograma 2: Tempo Previsto
plt.subplot(2, 2, 2)
sns.histplot(df['tempo_previsto'], kde=True, bins=30, color='olive')
plt.title('Distribuição do Tempo Previsto (h)')

# Histograma 3: Tempo Real
plt.subplot(2, 2, 3)
sns.histplot(df['tempo_real'], kde=True, bins=30, color='gold')
plt.title('Distribuição do Tempo Real (h)')

# Histograma 4: Variação de Tempo
plt.subplot(2, 2, 4)
sns.histplot(df['variacao_tempo'], kde=True, bins=30, color='salmon')
plt.title('Distribuição do Atraso/Adiantamento (h)')

plt.tight_layout()
plt.show()