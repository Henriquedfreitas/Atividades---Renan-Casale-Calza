import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime

st.set_page_config(
    page_title="Semáforo Inteligente",
    page_icon="🚦",
    layout="wide"
)

st.title("🚦 Sistema de Semáforo Inteligente")
st.subheader("Monitoramento em Tempo Real - Topologia Tree")

# Inicializa os sensores apenas na primeira execução
if "sensores" not in st.session_state:
    st.session_state.sensores = {
        "Norte": 12,
        "Sul": 7,
        "Leste": 18,
        "Oeste": 4
    }

# Função para calcular o tempo de verde
def calcular_tempo_verde(veiculos):
    if veiculos >= 15:
        return 20
    elif veiculos >= 8:
        return 15
    else:
        return 10

# Botão para iniciar/parar monitoramento
monitorando = st.toggle("Monitoramento Ativo", value=True)

# Espaços reservados para atualização dinâmica
status_container = st.empty()
tabela_container = st.empty()
grafico_container = st.empty()

if monitorando:

    # Simula alteração dos sensores
    for local in st.session_state.sensores:

        variacao = random.randint(-3, 3)

        novo_valor = (
            st.session_state.sensores[local]
            + variacao
        )

        st.session_state.sensores[local] = max(0, novo_valor)

    dados = []

    for local, veiculos in st.session_state.sensores.items():

        tempo_verde = calcular_tempo_verde(veiculos)

        dados.append({
            "Local": local,
            "Veículos": veiculos,
            "Tempo Verde (s)": tempo_verde
        })

    df = pd.DataFrame(dados)

    status_container.success(
        f"Última atualização: {datetime.now().strftime('%H:%M:%S')}"
    )

    tabela_container.dataframe(
        df,
        use_container_width=True
    )

    grafico_container.bar_chart(
        df.set_index("Local")["Veículos"]
    )

    # Aguarda 2 segundos
    time.sleep(2)

    # Atualiza automaticamente
    st.rerun()

else:
    st.warning("Monitoramento pausado.")
