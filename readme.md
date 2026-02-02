
🚀 Pipeline de Dados Pokémon: Da API ao Dashboard (Geração 1)
Este projeto foi desenvolvido como parte dos meus estudos em Engenharia de Dados e Business Intelligence. O objetivo foi criar um fluxo completo de dados (ETL), extraindo informações da PokeAPI, tratando-as com Python, armazenando em um banco de dados SQL via Docker e, por fim, criando visualizações interativas no Tableau.

🛠️ Tecnologias Utilizadas
Linguagem: Python 3.x

Bibliotecas: Pandas, Requests, SQLAlchemy

Banco de Dados: PostgreSQL

Infraestrutura: Docker (para subir o banco de dados)

Visualização: Tableau Public

📐 Arquitetura do Projeto
O projeto seguiu três etapas principais que simulam um ambiente real de análise de dados:

Extração (Python): Utilizei a biblioteca Requests para consumir dados da PokeAPI, focando nos 151 Pokémons originais (Fire Red/Leaf Green).

Carga (SQL/Docker): Através do SQLAlchemy, os dados de HP, Ataque e Tipos foram enviados para um container Docker rodando PostgreSQL.

Visualização (Tableau): Exportei os dados finais para o Tableau para criar análises estratégicas sobre o poder dos elementos.

📊 O Dashboard Final
No dashboard final, busquei trazer insights claros sobre a distribuição de poder em Kanto:

Treemap de Ataque: Uma visão hierárquica por tipo e junção de elementos, onde cada retângulo mostra a força média ofensiva.

Gráfico de Pizza: Representação da soma total de ataque por tipo, facilitando a visualização de quais elementos dominam o meta.

Design: Utilizei imagens dos Pokémons para tornar a visualização mais intuitiva e profissional.

🚀 Como rodar o projeto
Se você quiser testar no seu computador, precisará do Docker instalado:

Suba o banco de dados:

Bash

docker run --name db_pokemon -e POSTGRES_PASSWORD=pokemon123 -p 5432:5432 -d postgres
Execute o script Python: Certifique-se de ter o pandas e o sqlalchemy instalados e rode o arquivo main.py.

💡 Aprendizados
Como um desenvolvedor em constante evolução, este projeto me ensinou a lidar com:

Consumo de APIs complexas com dados aninhados.

Gerenciamento de containers para ambientes de desenvolvimento.

Conexão entre diferentes ferramentas (Python + SQL + Tableau).

Conecte-se comigo no LinkedIn! 

www.linkedin.com/in/gustavo-barreto-b47aa434a