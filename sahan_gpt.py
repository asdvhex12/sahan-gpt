import streamlit as st
from huggingface_hub import InferenceClient
from ddgs import DDGS
if "google3715133a42ff8f03" in st.query_params:
    st.write("google-site-verification: google3715133a42ff8f03.html")
    st.stop()
# --- 1. EN ÖNEMLİ KURAL: BU SATIR HER ŞEYDEN ÖNCE GELMELİ ---
st.set_page_config(page_title="ŞahanGPT PRO", page_icon="🦅", layout="wide")

# --- 2. GOOGLE DOĞRULAMA KODU (BURAYI DÜZENLE) ---
# Google'ın verdiği o <meta ... /> kodunu buraya yapıştır
google_meta_etiketi = '<meta name="google-site-verification" content="dfBGwPR996yqbfjiPhkNVCFF8OOktT-xEZunDn8ylgY" />'

st.markdown(f"""
    <head>
        {google_meta_etiketi}
    </head>
    """, unsafe_allow_html=True)

# --- 3. TASARIM VE CSS ---
st.markdown("""
    <style>
    .stApp { background: radial-gradient(circle at top right, #0a0a12, #101025, #000000); color: #ffffff; }
    .main-title { color: #00d4ff; text-align: center; font-size: 50px; font-weight: 900; text-shadow: 0px 0px 15px #00d4ff; }
    .stChatMessage { background: rgba(255, 255, 255, 0.05) !important; border-radius: 15px !important; border: 1px solid rgba(0, 212, 255, 0.1) !important; }
    </style>
    """, unsafe_allow_html=True)

# --- 4. API VE SOHBET AYARLARI ---
HF_TOKEN = st.secrets["HF_TOKEN"]
client = InferenceClient(api_key=HF_TOKEN)

st.markdown('<h1 class="main-title">🦅 ŞAHANGPT PRO</h1>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Şahan'a sor..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        
        with st.status("🚀 Şahan İşlem Yapıyor...", expanded=False) as status:
            internet_context = ""
            try:
                with DDGS() as ddgs:
                    results = list(ddgs.text(prompt, max_results=2))
                    internet_context = "\n".join([r.get('body', '') for r in results])
                st.write("✅ İnternet tarandı.")
            except: pass

            talimat = f"Sen ŞahanGPT'is. Mustafa'nın kankasısın. Gamer gibi konuş. Bilgi: {internet_context}"

            try:
                stream = client.chat.completions.create(
                    model="Qwen/Qwen2.5-72B-Instruct",
                    messages=[{"role": "system", "content": talimat}, {"role": "user", "content": prompt}],
                    max_tokens=1000,
                    stream=True,
                )
                for chunk in stream:
                    if hasattr(chunk, 'choices') and len(chunk.choices) > 0:
                        content = chunk.choices[0].delta.content
                        if content:
                            full_response += str(content)
                            placeholder.markdown(full_response + "▌")
                status.update(label="✨ Bitti!", state="complete")
            except Exception as e:
                st.error(f"Kanka teknik bir arıza: {e}")

        placeholder.markdown(full_response)
        st.session_state.messages.append({"role": "assistant", "content": full_response})
