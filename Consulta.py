import sqlite3
from Paciente import Paciente
from Data import Data

# Função para conectar ao banco
def conectar():
    return sqlite3.connect("hospital.db")

# Classe Consulta
class Consulta:
    def __init__(self):
        # Cria a tabela de consultas se não existir
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS consultas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_paciente TEXT NOT NULL,
                cpf TEXT NOT NULL,
                sintomas TEXT NOT NULL,
                data TEXT NOT NULL,
                horario TEXT NOT NULL
            )
        """)
        conexao.commit()
        conexao.close()

    # Agendar consulta
    def agendar_consulta(self, paciente: Paciente, data, horario):
        nova_data = Data(data, horario)

        conexao = conectar()
        cursor = conexao.cursor()

        # Insere a consulta no banco
        cursor.execute(
            "INSERT INTO consultas (nome_paciente, cpf, sintomas, data, horario) VALUES (?, ?, ?, ?, ?)",
            (paciente.nome, paciente.cpf, paciente.sintomas, data, horario)
        )

        conexao.commit()
        conexao.close()
        return True

    # Listar todas as consultas
    def listar_consultas(self):
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM consultas")
        consultas = cursor.fetchall()
        conexao.close()
        return consultas

    # Atualizar sintomas pelo CPF e data da consulta
    def atualizar_sintomas(self, cpf, data, novo_sintoma):
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "UPDATE consultas SET sintomas = ? WHERE cpf = ? AND data = ?",
            (novo_sintoma, cpf, data)
        )
        conexao.commit()
        conexao.close()

    # Deletar consulta pelo CPF e data
    def deletar_consulta(self, cpf, data):
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "DELETE FROM consultas WHERE cpf = ? AND data = ?",
            (cpf, data)
        )
        conexao.commit()
        conexao.close()
