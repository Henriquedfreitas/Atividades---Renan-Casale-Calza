```python
import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime

st.set_page_config(
    page_title="Central IoT - São Paulo",
    page_icon="🚦",
    layout="wide"
)

# Função que define o tempo do sinal verde
def calcular_tempo_verde(veiculos):
    if veiculos >= 15:
        return 20
    elif veiculos >= 8:
        return 15
    else:
        return 10


# Sensores simulados dos bairros
if "bairros" not in st.session_state:
    st.session_state.bairros = {
        "Santana (Zona Norte)": 12,
        "Santo Amaro (Zona Sul)": 8,
        "Tatuapé (Zona Leste)": 18,
        "Pinheiros (Zona Oeste)": 6
    }


st.title("🚦 Sistema de Semáforo Inteligente")
st.subheader("Topologia Tree - Cidade de São Paulo")

st.markdown("""
### Estrutura da Rede

**Central IoT**
- Zona Norte → Santana
- Zona Sul → Santo Amaro
- Zona Leste → Tatuapé
- Zona Oeste → Pinheiros
""")

monitoramento = st.toggle(
    "Monitoramento em Tempo Real",
    value=True
)

if monitoramento:

    # Simulação das leituras dos sensores
    for bairro in st.session_state.bairros:

        variacao = random.randint(-3, 3)

        novo_valor = (
            st.session_state.bairros[bairro]
            + variacao
        )

        st.session_state.bairros[bairro] = max(
            0,
            novo_valor
        )

    dados = []

    for bairro, veiculos in st.session_state.bairros.items():

        tempo_verde = calcular_tempo_verde(
            veiculos
        )

        dados.append({
            "Bairro": bairro,
            "Veículos Detectados": veiculos,
            "Tempo de Verde (s)": tempo_verde
        })

    df = pd.DataFrame(dados)

    st.success(
        f"Última atualização: "
        f"{datetime.now().strftime('%H:%M:%S')}"
    )

    # Métricas dos bairros
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total de Veículos",
            int(df["Veículos Detectados"].sum())
        )

    with col2:
        st.metric(
            "Bairros Monitorados",
            len(df)
        )

    st.markdown("## Central de Gerenciamento")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.markdown("## Fluxo de Veículos por Bairro")

    st.bar_chart(
        df.set_index("Bairro")[
            "Veículos Detectados"
        ]
    )

    st.markdown("## Tempo de Verde por Bairro")

    st.bar_chart(
        df.set_index("Bairro")[
            "Tempo de Verde (s)"
        ]
    )

    # Atualização automática
    time.sleep(2)
    st.rerun()

else:
    st.warning(
        "Monitoramento pausado."
    )
```
