import streamlit as st
st.title('Orçamento de montagem do seu PC🖥️')
st.subheader('Veja o valor para montar o seu Computador!')
st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQndJDWaWKW1MVzIyW1ZQpFqKwM8jS-XP4drw&s')

placa_mae = st.number_input("Preço da Placa Mãe (R$)", min_value=0.0, step=50.0)
processador = st.number_input("Preço do Processador (R$)", min_value=0.0, step=50.0)
ram = st.number_input("Preço da Memória RAM (R$)", min_value=0.0, step=10.0)
armazenamento = st.number_input("Preço do SSD/HD (R$)", min_value=0.0, step=10.0)
gpu = st.number_input("Preço da Placa de Vídeo (R$)", min_value=0.0, step=50.0)
fonte = st.number_input("Preço da Fonte (R$)", min_value=0.0, step=10.0)
gabinete = st.number_input("Preço do Gabinete (R$)", min_value=0.0, step=10.0)

st.divider()

monitor = st.number_input("Preço do Monitor (R$)", min_value=0.0, step=50.0)
teclado = st.number_input("Preço do Teclado (R$)", min_value=0.0, step=10.0)
mouse = st.number_input("Preço do Mouse (R$)", min_value=0.0, step=10.0)

total = (placa_mae + processador + ram + armazenamento + 
         gpu + fonte + gabinete + monitor + teclado + mouse)

st.write("---")
st.header(f"Total do Orçamento: R$ {total:,.2f}")

if total > 5000:
    st.warning("Eita, esse PC está ficando potente (e caro)! 💸")
elif total > 0:
    st.success("Belo setup! Orçamento dentro do planejado. ✅")