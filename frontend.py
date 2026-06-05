import requests
import streamlit as st


BASE_URL= "https://gezi-rehberi-0bdq.onrender.com"
STRAPI_TOKEN= "aa8ca3fc92aa4f6faddb16fbd6d8089c745376d3d4b1f0c978ee2d7f376c8b1d665ccbae2292065cc97f0dde151576905ed48530bbf3468703e9436cc56297fd4f8c5b6ded5a6f5315a9d5331fb2817439204172cc1ec297d1c38bd5e5fb997a2dbcf9e6c3e1571cf021807438f5d9c0db3cafc9d2761ff75896a06a1856bc25"

headers={
    "Authorization": f"Bearer {STRAPI_TOKEN}",
    "Content-Type":"application/json"
}

st.set_page_config(page_title="Gezi Rehberi", page_icon="🐱‍🏍", layout="centered")

st.title="Dinamik Gezi Rehberi"
st.markdown="Bu web sitesi Strapi ve Streamlit kullanılarak yapılmıştır."

st.divider()

@st.cache_data
def makaleleri_getir():
    url=f"{BASE_URL}/api/yazis?populate=*"

    res=requests.get(url, headers=headers)

    if res.ok:
        ham_veri=res.json().get("data",[])
        return ham_veri
    return []

articles=makaleleri_getir()

if not articles:
    st.warning("Herhangi bir içerik bulunamadı")
else:
    for a in articles:
        baslik=a.get("Baslik","Başlıksız Makale")
        icerik=a.get("Icerik2", "İçeriksiz makale")

        with st.expander(f"{baslik}"):
            st.write(icerik)

st.sidebar.success("Site Durumu: Site çalışıyor maşallah")
st.sidebar.info("Görsel Programlama dersi")
