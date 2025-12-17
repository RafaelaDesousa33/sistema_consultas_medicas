import streamlit as st
from Paciente import Paciente
from Consulta import Consulta

# Cria o objeto Consulta (conecta ao banco e cria a tabela se não existir)
consultas = Consulta()

st.title("Sistema de Consultas Médicas")

st.header("Agendar Consulta")
nome = st.text_input("Nome do paciente")
cpf = st.text_input("CPF do paciente (11 dígitos)")
sintomas = st.text_input("Sintomas")
data = st.date_input("Data da consulta")
horario = st.text_input("Horário (hh:mm)")

if st.button("Agendar"):
    if nome and cpf and sintomas and data and horario:
        paciente = Paciente(nome, cpf, sintomas)
        consultas.agendar_consulta(paciente, data.strftime("%d/%m/%Y"), horario)
        st.success("Consulta agendada com sucesso!")
    else:
        st.error("Preencha todos os campos antes de agendar.")

st.header("Listar Consultas")
if st.button("Mostrar Consultas"):
    todas = consultas.listar_consultas()
    if todas:
        st.table(todas)
    else:
        st.info("Nenhuma consulta encontrada.")

st.header("Atualizar Sintomas")
cpf_update = st.text_input("CPF do paciente para atualizar sintomas", key="cpf_update")
data_update = st.date_input("Data da consulta para atualizar", key="data_update")
novo_sintoma = st.text_input("Novo sintoma", key="novo_sintoma")

if st.button("Atualizar Sintomas"):
    if cpf_update and data_update and novo_sintoma:
        consultas.atualizar_sintomas(cpf_update, data_update.strftime("%d/%m/%Y"), novo_sintoma)
        st.success("Sintomas atualizados com sucesso!")
    else:
        st.error("Preencha todos os campos para atualizar sintomas.")

st.header("Deletar Consulta")
cpf_del = st.text_input("CPF do paciente para deletar consulta", key="cpf_del")
data_del = st.date_input("Data da consulta para deletar", key="data_del")

if st.button("Deletar Consulta"):
    if cpf_del and data_del:
        consultas.deletar_consulta(cpf_del, data_del.strftime("%d/%m/%Y"))
        st.warning("Consulta deletada com sucesso!")
    else:
        st.error("Preencha CPF e data para deletar a consulta.")


