import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Configuração inicial e carregamento dos dados
sns.set_theme(style="whitegrid")
df = pd.read_csv('entregas_logistica.csv')

# 2. Gerando os gráficos
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Pizza 1: Clima
df['clima'].value_counts().plot.pie(autopct='%1.1f%%', ax=axes[0], colors=sns.color_palette('pastel'), startangle=90)
axes[0].set_title('Proporção de Entregas por Clima')
axes[0].set_ylabel('')

# Pizza 2: Tipo de Transporte
df['tipo_transporte'].value_counts().plot.pie(autopct='%1.1f%%', ax=axes[1], colors=sns.color_palette('Set2'), startangle=90)
axes[1].set_title('Proporção por Tipo de Transporte')
axes[1].set_ylabel('')

# Pizza 3: Taxa Geral de Atrasos
df['atraso'].map({0: 'No Prazo', 1: 'Atrasado'}).value_counts().plot.pie(autopct='%1.1f%%', ax=axes[2], colors=['#2ecc71', '#e74c3c'], startangle=90)
axes[2].set_title('Status Geral das Entregas')
axes[2].set_ylabel('')

plt.tight_layout()
plt.show()