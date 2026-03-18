import streamlit as st

# --- 1. SAYFA AYARLARI ---
st.set_page_config(page_title="ŞahanGPT PRO", page_icon="🦅")

# --- 2. GOOGLE DOĞRULAMA (SİTENİN EN ÜSTÜNDE GÖRÜNECEK) ---
# Bot siteye girdiğinde direkt bu metni okuyacak
st.code("google-site-verification: google3715133a42ff8f03.html")
st.write("---") # Araya bir çizgi çekelim

# --- 3. ŞAHANGPT ANA İÇERİK ---
st.title("🦅 ŞahanGPT PRO SİSTEMİ")
st.success("Sistem Aktif! Google Doğrulaması Bekleniyor...")

# Buraya eski sohbet kodlarını veya diğer özelliklerini ekleyebilirsin
st.info("Musta kanka, bu yukarıdaki kod Google botu için oraya eklendi. Onay gelince kaldırırız.")
