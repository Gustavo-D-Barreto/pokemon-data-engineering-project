import requests
import pandas as pd
from sqlalchemy import create_engine




# 1. Configuração da Conexão com o Banco de Dados (Docker)
# Ajuste 'postgresql' para 'mysql' se for o caso. 
# 'localhost' funciona se o Python estiver rodando na mesma máquina que o Docker.
# No seu script Python:
USUARIO = 'postgres'      # Usuário padrão
SENHA = 'pokemon123'      # A senha que definimos no comando 'docker run'
HOST = 'localhost'
PORTA = '5432'
DATABASE = 'postgres'     # O Postgres cria um banco padrão chamado 'postgres'

engine = create_engine(f'postgresql://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{DATABASE}')

def fetch_pokemon_data():
    pokemon_list = []
    print("Iniciando extração atualizada (com tipos)...")

    for i in range(1, 152):
        response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{i}')
        if response.status_code == 200:
            data = response.json()
            
            stats = {stat['stat']['name']: stat['base_stat'] for stat in data['stats']}
            
            # Extraindo a lista de tipos
            # O Pokémon pode ter 1 ou 2 tipos
            types_list = [t['type']['name'] for t in data['types']]
            
            pokemon_info = {
                'id': data['id'],
                'nome': data['name'].capitalize(),
                'hp': stats.get('hp'),
                'ataque': stats.get('attack'),
                'tipo_1': types_list[0],
                'tipo_2': types_list[1] if len(types_list) > 1 else None # Se não tiver 2º tipo, fica nulo
            }
            pokemon_list.append(pokemon_info)
            print(f"Coletado: {pokemon_info['nome']} ({pokemon_info['tipo_1']})")
        
    return pokemon_list
    

# 2. Execução do Fluxo
try:
    # Extração
    dados = fetch_pokemon_data()
    
    # Transformação (Pandas)
    df = pd.DataFrame(dados)
    
    # 3. Carga (SQL)
    # O comando 'to_sql' cria a tabela automaticamente se ela não existir
    df.to_sql('stats_pokemon', con=engine, if_exists='replace', index=False)
    
    print("\nSucesso! Os dados foram transferidos para a tabela 'stats_pokemon' no SQL.")

except Exception as e:
    print(f"\nOcorreu um erro: {e}")



import os

# Tenta o caminho padrão, se não existir, tenta o do OneDrive
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
if not os.path.exists(desktop):
    desktop = os.path.join(os.environ['USERPROFILE'], 'OneDrive', 'Desktop')

caminho_arquivo = os.path.join(desktop, 'dados_pokemon_projeto.csv')

# O restante do código continua igual...
df_para_tableau = pd.read_sql('SELECT * FROM stats_pokemon', con=engine)
df_para_tableau.to_csv(caminho_arquivo, index=False)

print(f"\nSucesso! Arquivo salvo em: {caminho_arquivo}")