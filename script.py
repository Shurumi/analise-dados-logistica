import pandas as pd
import numpy as np

print("Recalculando rotas e recriando a base de dados...")

# Semente para manter os mesmos dados
np.random.seed(42)
n_entregas = 2000

# 1. Gerando ID e Tipo de Transporte PRIMEIRO
id_entrega = np.arange(1, n_entregas + 1)
transportes = ['Moto', 'Van', 'Caminhão']
tipo_transporte = np.random.choice(transportes, n_entregas, p=[0.3, 0.4, 0.3])

# 2. Gerando Distâncias CONDICIONADAS ao veículo
distancia_km = np.zeros(n_entregas)
distancia_km[tipo_transporte == 'Moto'] = np.random.uniform(2, 50, sum(tipo_transporte == 'Moto'))
distancia_km[tipo_transporte == 'Van'] = np.random.uniform(20, 200, sum(tipo_transporte == 'Van'))
distancia_km[tipo_transporte == 'Caminhão'] = np.random.uniform(100, 800, sum(tipo_transporte == 'Caminhão'))
distancia_km = distancia_km.round(1)

# 3. Gerando Clima
climas = ['Ensolarado', 'Nublado', 'Chuvoso', 'Tempestade']
clima = np.random.choice(climas, n_entregas, p=[0.5, 0.3, 0.15, 0.05])

# 4. Calculando Tempos (Motos rodam mais devagar na cidade, caminhões mais rápido na rodovia)
velocidade_media = np.where(tipo_transporte == 'Moto', 40, 
                   np.where(tipo_transporte == 'Van', 60, 70))
tempo_previsto = (distancia_km / velocidade_media).round(1)

# 5. Calculando impactos do clima no tempo real
impacto_clima = np.where(clima == 'Tempestade', np.random.uniform(2, 5, n_entregas),
                np.where(clima == 'Chuvoso', np.random.uniform(0.5, 2, n_entregas), 
                np.random.uniform(-0.5, 0.5, n_entregas)))

tempo_real = np.maximum(0.1, tempo_previsto + impacto_clima).round(1)

# 6. Definindo Atrasos
atraso = np.where(tempo_real > (tempo_previsto * 1.1), 1, 0)

# 7. Salvando a base corrigida
df_entregas = pd.DataFrame({
    'id_entrega': id_entrega,
    'distancia_km': distancia_km,
    'tempo_previsto': tempo_previsto,
    'tempo_real': tempo_real,
    'clima': clima,
    'tipo_transporte': tipo_transporte,
    'atraso': atraso
})

df_entregas.to_csv('entregas_logistica.csv', index=False)
print("Base de dados atualizada! As motos agora fazem rotas curtas.")