Sistema de Consultas Médicas

Este projeto consiste em um sistema de gerenciamento de consultas médicas, desenvolvido em Python, com foco na aplicação prática de Programação Orientada a Objetos, integração com banco de dados e interface web.

O sistema permite cadastrar, listar e atualizar consultas de forma organizada, simulando um cenário real de uso em sistemas administrativos da área da saúde.

Funcionalidades

Cadastro de consultas médicas

Listagem de consultas armazenadas no banco de dados

Atualização de sintomas de uma consulta existente

Interface web interativa utilizando Streamlit

Separação de responsabilidades através de classes

Tecnologias Utilizadas

Python

Streamlit

Banco de dados relacional

Programação Orientada a Objetos

Estrutura do Projeto

O projeto foi organizado de forma modular para facilitar manutenção e escalabilidade:

Classes responsáveis pelas entidades do sistema (Paciente, Consulta, Data)

Camada de acesso ao banco de dados

Interface gráfica desenvolvida com Streamlit

Objetivo do Projeto

O principal objetivo deste projeto é praticar o desenvolvimento de sistemas completos, indo além de scripts simples, integrando lógica de backend, persistência de dados e interface para o usuário final.

O sistema foi desenvolvido como parte do aprendizado em desenvolvimento de software e pode ser expandido com novas funcionalidades, como autenticação de usuários, histórico de consultas ou relatórios.

Como Executar o Projeto

Clone o repositório:

git clone https://github.com/RafaelaDesousa33/sistema_consultas_medicas.git


Crie e ative um ambiente virtual:

python -m venv venv
venv\Scripts\activate


Instale as dependências:

pip install -r requirements.txt


Execute a aplicação:

streamlit run app.py


Sugestões de melhorias são bem-vindas.
Fique à vontade para abrir issues ou propor alterações no projeto.
