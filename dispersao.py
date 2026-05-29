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

# Dispersão 1: Distância vs Tempo Real
plt.subplot(2, 2, 1)
sns.scatterplot(data=df, x='distancia_km', y='tempo_real', alpha=0.5)
plt.title('Distância vs Tempo Real')

# Dispersão 2: Tempo Previsto vs Tempo Real (com cor para Atraso)
plt.subplot(2, 2, 2)
sns.scatterplot(data=df, x='tempo_previsto', y='tempo_real', hue='atraso', palette='coolwarm', alpha=0.6)
plt.title('Tempo Previsto vs Tempo Real')

# Dispersão 3: Distância vs Tempo Previsto
plt.subplot(2, 2, 3)
sns.scatterplot(data=df, x='distancia_km', y='tempo_previsto', color='purple', alpha=0.5)
plt.title('Distância vs Tempo Previsto')

# Dispersão 4: Tempo Real vs Variação de Tempo (separado por Transporte)
plt.subplot(2, 2, 4)
sns.scatterplot(data=df, x='tempo_real', y='variacao_tempo', hue='tipo_transporte', alpha=0.6)
plt.title('Tempo Real vs Variação por Transporte')

plt.tight_layout()
plt.show()