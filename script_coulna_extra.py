import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração de estilo para deixar os gráficos mais bonitos e profissionais
sns.set_theme(style="whitegrid")

# Carregando o banco de dados que geramos anteriormente
df = pd.read_csv('entregas_logistica.csv')

# Criando uma variável de variação (Tempo Real - Tempo Previsto) para enriquecer as análises
df['variacao_tempo'] = df['tempo_real'] - df['tempo_previsto']