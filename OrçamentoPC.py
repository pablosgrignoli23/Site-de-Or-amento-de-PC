import streamlit as st
st.title('Orçamento de montagem do seu PC🖥️')
st.subheader('Veja o valor para montar o seu Computador!')
st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQndJDWaWKW1MVzIyW1ZQpFqKwM8jS-XP4drw&s')

st.subheader("Quanto você pretende gastar?")
orcamento_disponivel = st.number_input("Digite seu orçamento total (R$)", min_value=0.0, value=3000.0, step=100.0)

st.divider()

st.subheader("Insira os preços das peças:")

col1, col2 = st.columns(2)

with col1:
    placa_mae = st.number_input("Placa Mãe (R$)", min_value=0.0)
    processador = st.number_input("Processador (R$)", min_value=0.0)
    ram = st.number_input("Memória RAM (R$)", min_value=0.0)
    armazenamento = st.number_input("SSD/HD (R$)", min_value=0.0)
    gpu = st.number_input("Placa de Vídeo (R$)", min_value=0.0)

with col2:
    fonte = st.number_input("Fonte (R$)", min_value=0.0)
    gabinete = st.number_input("Gabinete (R$)", min_value=0.0)
    monitor = st.number_input("Monitor (R$)", min_value=0.0)
    teclado = st.number_input("Teclado (R$)", min_value=0.0)
    mouse = st.number_input("Mouse (R$)", min_value=0.0)

total_pecas = (placa_mae + processador + ram + armazenamento + 
               gpu + fonte + gabinete + monitor + teclado + mouse)

sobra_ou_falta = orcamento_disponivel - total_pecas

st.divider()

st.header(f"Total das Peças: R$ {total_pecas:,.2f}")

if total_pecas > 0:
    if total_pecas <= orcamento_disponivel:
        st.success(f"✅ Dentro do orçamento! Ainda restam **R$ {sobra_ou_falta:,.2f}**.")
    else:
        st.error(f"⚠️ Orçamento estourado em **R$ {abs(sobra_ou_falta):,.2f}**!")

progresso = min(total_pecas / orcamento_disponivel, 1.0) if orcamento_disponivel > 0 else 0
st.write(f"Uso do orçamento: {progresso*100:.1f}%")
st.progress(progresso)