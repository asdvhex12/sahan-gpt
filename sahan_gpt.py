import streamlit as st
import requests

# --- 1. SAYFA AYARLARI ---
st.set_page_config(page_title="ŞahanGPT PRO", page_icon="🦅", layout="centered")

# --- 2. GOOGLE DOĞRULAMA (EN ÜSTTE VE GÖRÜNÜR) ---
# Botun kaçırmaması için burayı sabit tutuyoruz
st.code("google-site-verification: google3715133a42ff8f03.html")

# --- 3. HUGGING FACE AYARLARI (BOTUN BEYNİ) ---
# Streamlit Secrets kısmına HF_TOKEN eklediğinden emin ol!
API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
headers = {"Authorization": f"Bearer {st.secrets['HF_TOKEN']}"}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

# --- 4. ANA ARAYÜZ ---
st.title("🦅 ŞahanGPT PRO")
st.subheader("Hoş geldin Musta! Sistem Hazır.")

# Sohbet Geçmişi Başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mesajları Ekrana Yazdır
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
            # Botun cevabı üretmesi
            output = query({"inputs": prompt, "parameters": {"max_new_tokens": 500}})
            
            # Hata kontrolü ve yanıtı temizleme
            try:
                full_text = output[0]['generated_text']
                # Mistral bazen soruyu da içine katar, sadece cevabı alalım
                answer = full_text.split("[/INST]")[-1] if "[/INST]" in full_text else full_text
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except:
                st.error("Kanka HF_TOKEN hatası veya API yoğunluğu var. Secrets kısmını kontrol et!")
