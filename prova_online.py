import streamlit as st
import pandas as pd
import os
from pathlib import Path

# Configuração da página
st.set_page_config(page_title="Prova Online CFS", layout="wide")

# Caminho dos arquivos
ARQUIVO_COMPLETO = r"C:\Users\Ygor de Moraes\Downloads\Provas CFS\bancode provas\provas_cfs_com_gabarito.csv"

# Inicializar session state
if 'pagina_atual' not in st.session_state:
    st.session_state.pagina_atual = 0
if 'respostas' not in st.session_state:
    st.session_state.respostas = {}
if 'verificados' not in st.session_state:
    st.session_state.verificados = {}

def carregar_prova(ano):
    """Carrega o arquivo CSV completo e filtra pelo ano"""
    try:
        df = pd.read_csv(ARQUIVO_COMPLETO, encoding='utf-8')
    except:
        df = pd.read_csv(ARQUIVO_COMPLETO, encoding='latin-1')
    
    df.columns = df.columns.str.lower().str.strip()
    return df[df['ano'] == ano]

def exibir_questao(questao, idx):
    """Exibe uma questão com suas alternativas e botão de verificação"""
    st.markdown(f"### Questão {questao['numero']} - {questao.get('disciplina', 'N/A')}")
    st.markdown(f"**{questao['enunciado']}**")
    st.markdown("---")
    
    chave = f"q_{questao['ano']}_{questao['numero']}"
    gabarito = str(questao.get('gabarito', '')).strip().upper()
    
    # Opções de resposta
    letras = ['A', 'B', 'C', 'D']
    opcoes = []
    for letra in letras:
        col_name = f"alternativa_{letra.lower()}"
        if col_name in questao and pd.notna(questao[col_name]):
            opcoes.append(f"{letra}) {questao[col_name]}")
    
    resposta_atual = st.session_state.respostas.get(chave, None)
    resposta = st.radio(
        "Selecione sua resposta:",
        opcoes,
        key=f"radio_{chave}",
        index=opcoes.index(resposta_atual) if resposta_atual in opcoes else None
    )
    
    if resposta:
        st.session_state.respostas[chave] = resposta
    
    # Botão para verificar a resposta
    if st.button("✅ Verificar Resposta", key=f"verificar_{chave}"):
        letra_escolhida = resposta.split(")")[0] if ")" in resposta else ""
        if letra_escolhida == gabarito:
            st.success(f"🎯 Resposta correta! ({gabarito})")
            st.session_state.verificados[chave] = True
        else:
            st.error(f"❌ Incorreto. O gabarito é **{gabarito}**.")
            st.session_state.verificados[chave] = False

    # Se já foi verificado anteriormente, manter feedback
    elif chave in st.session_state.verificados:
        if st.session_state.verificados[chave]:
            st.success(f"🎯 Resposta correta! ({gabarito})")
        else:
            st.error(f"❌ Incorreto. O gabarito é **{gabarito}**.")

    st.markdown("---")

def main():
    st.title("🎓 Prova Online CFS")
    st.markdown("---")
    
    # Sidebar
    st.sidebar.title("Configurações")
    anos_disponiveis = list(range(2025, 2013, -1))
    ano_selecionado = st.sidebar.selectbox("Selecione o ano da prova:", anos_disponiveis)
    
    df_prova = carregar_prova(ano_selecionado)
    
    if df_prova is None or df_prova.empty:
        st.error("Não foi possível carregar a prova selecionada.")
        return
    
    total_questoes = len(df_prova)
    questoes_por_pagina = 10
    total_paginas = (total_questoes + questoes_por_pagina - 1) // questoes_por_pagina
    
    # Sidebar info
    st.sidebar.markdown(f"**Total de questões:** {total_questoes}")
    st.sidebar.markdown(f"**Página atual:** {st.session_state.pagina_atual + 1} de {total_paginas}")
    st.sidebar.markdown(f"**Questões respondidas:** {len(st.session_state.respostas)}")
    
    inicio = st.session_state.pagina_atual * questoes_por_pagina
    fim = min(inicio + questoes_por_pagina, total_questoes)
    
    st.markdown(f"## Questões {inicio + 1} a {fim}")
    for idx in range(inicio, fim):
        questao = df_prova.iloc[idx]
        exibir_questao(questao, idx)
    
    # Navegação
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.session_state.pagina_atual > 0:
            if st.button("⬅️ Anterior"):
                st.session_state.pagina_atual -= 1
                st.rerun()
    with col3:
        if st.session_state.pagina_atual < total_paginas - 1:
            if st.button("Próxima ➡️"):
                st.session_state.pagina_atual += 1
                st.rerun()
    
    # Resetar respostas
    st.sidebar.markdown("---")
    if st.sidebar.button("🔄 Limpar todas as respostas"):
        st.session_state.respostas = {}
        st.session_state.verificados = {}
        st.session_state.pagina_atual = 0
        st.rerun()

if __name__ == "__main__":
    main()