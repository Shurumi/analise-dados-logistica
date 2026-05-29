import pandas as pd
import numpy as np

# Semente para garantir que os dados gerados sejam sempre os mesmos
np.random.seed(42)

# Quantidade de entregas para a análise
n_entregas = 2000

# 1. Gerando id_entrega
id_entrega = np.arange(1, n_entregas + 1)

# 2. Gerando distancia_km (entre 5km e 800km)
distancia_km = np.random.uniform(5, 800, n_entregas).round(1)

# 3. Gerando tipo_transporte
transportes = ['Moto', 'Van', 'Caminhão']
tipo_transporte = np.random.choice(transportes, n_entregas, p=[0.3, 0.4, 0.3])

# 4. Gerando clima
climas = ['Ensolarado', 'Nublado', 'Chuvoso', 'Tempestade']
clima = np.random.choice(climas, n_entregas, p=[0.5, 0.3, 0.15, 0.05])

# 5. Calculando tempo_previsto (em horas) com base na distância
# Ex: Caminhão é mais lento, moto é mais rápida
velocidade_media = np.where(tipo_transporte == 'Moto', 60, 
                   np.where(tipo_transporte == 'Van', 70, 50))
tempo_previsto = (distancia_km / velocidade_media).round(1)

# 6. Calculando tempo_real com impactos do clima
# Tempestade e chuva adicionam tempo (atraso)
impacto_clima = np.where(clima == 'Tempestade', np.random.uniform(2, 5, n_entregas),
                np.where(clima == 'Chuvoso', np.random.uniform(0.5, 2, n_entregas), 
                np.random.uniform(-0.5, 0.5, n_entregas))) # Ensolarado/Nublado variação normal

tempo_real = np.maximum(0.1, tempo_previsto + impacto_clima).round(1)

# 7. Criando o target binário de atraso (1 = Atrasou, 0 = No prazo)
# Vamos considerar atraso se o tempo real passou de 10% do tempo previsto
atraso = np.where(tempo_real > (tempo_previsto * 1.1), 1, 0)

# Montando o DataFrame
df_entregas = pd.DataFrame({
    'id_entrega': id_entrega,
    'distancia_km': distancia_km,
    'tempo_previsto': tempo_previsto,
    'tempo_real': tempo_real,
    'clima': clima,
    'tipo_transporte': tipo_transporte,
    'atraso': atraso
})

# Salvando em CSV
df_entregas.to_csv('entregas_logistica.csv', index=False)
print("Dataset 'entregas_logistica.csv' criado com sucesso com", n_entregas, "linhas!")