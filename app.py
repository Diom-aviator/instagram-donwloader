import os
import streamlit as st
import yt_dlp

# Configuração da página
st.set_page_config(
    page_title="InstaDownloader - Reels & Stories",
    page_icon="📥",
    layout="centered",
)

st.title("📥 Baixador de Reels e Stories do Instagram")
st.write(
    "Cole o link do Reels ou do Story do Instagram abaixo para baixar o"
    " vídeo diretamente."
)

# Campo de entrada do link
url = st.text_input("Cole o link do Instagram aqui:")

if st.button("Baixar Mídia", type="primary"):
  if not url:
    st.warning("Por favor, insira um link válido.")
  else:
    with st.spinner("Baixando o conteúdo... Por favor, aguarde."):
      try:
        # Configurações do yt-dlp apontando para a sua pasta
        ydl_opts = {
            "outtmpl": "download-Instagram-link/%(id)s.%(ext)s",
            "format": "best",
            "quiet": True,
        }

        # Cria a pasta 'download-Instagram-link' se não existir
        os.makedirs("download-Instagram-link", exist_ok=True)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
          info = ydl.extract_info(url, download=True)
          filename = ydl.prepare_filename(info)

        # Exibe o sucesso e disponibiliza o botão de download para o usuário
        st.success("Download realizado com sucesso!")

        if os.path.exists(filename):
          with open(filename, "rb") as file:
            st.download_button(
                label="💾 Clique aqui para salvar o arquivo",
                data=file,
                file_name=os.path.basename(filename),
                mime="video/mp4",
            )
        else:
          st.error(
              "O arquivo foi baixado, mas não foi encontrado para envio."
          )

      except Exception as e:
        st.error(f"Ocorreu um erro ao baixar: {e}")
        st.info(
            "Nota: Para Stories privados ou contas fechadas, o Instagram exige"
            " autenticação. Certifique-se de que o link é público."
        )

# Rodapé explicativo
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>Desenvolvido com Python &"
    " Streamlit</p>",
    unsafe_allow_html=True,
)