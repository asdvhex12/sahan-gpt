import streamlit as st
import requests

# --- 1. SAYFA AYARLARI ---
st.set_page_config(page_title="ŞahanGPT v6", page_icon="🦅", layout="centered")

# --- 2. GOOGLE DOĞRULAMA (EN ÜSTTE) ---
# Google botu burayı okuyup onay verecek
st.code("google-site-verification: google3715133a42ff8f03.html")
st.write("---")

# --- 3. HUGGING FACE BAĞLANTISI ---
# Mistral-7B modeli kullanıyoruz, hızlı ve zekidir
API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"

def query(payload):
    # Şifreyi Streamlit Secrets'tan çekiyoruz
    headers = {"Authorization": f"Bearer {st.secrets['HF_TOKEN']}"}
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

# --- 4. SOHBET ARAYÜZÜ ---
st.title("🦅 ŞahanGPT v6")
st.info("Sahiplik doğrulaması ve yapay zeka aktif, Musta kanka!")

# Mesaj Geçmişini Başlat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Eski Mesajları Göster
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Kullanıcı Girişi
if prompt := st.chat_input("Şahan'a bir şey sor..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Şahan düşünüyor..."):
            try:
                # Botun yanıt üretmesi
                data = query({"inputs": f"[INST] {prompt} [/INST]", "parameters": {"max_new_tokens": 500}})
                
                # Yanıtı temizle ve ekrana bas
                full_response = data[0]['generated_text']
                answer = full_response.split("[/INST]")[-1].strip()
                
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error("Kanka bir sorun var! Streamlit Secrets kısmına HF_TOKEN'ı doğru girdiğinden emin ol.")
                st.write(f"Hata detayı: {e}")
