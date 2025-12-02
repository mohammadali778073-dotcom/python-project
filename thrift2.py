import streamlit as st

st.set_page_config(page_title="DRIPT – Thrift Store", layout="wide")

# ----------------- NAVBAR -----------------
st.markdown("""
<style>
.navbar {
    background-color: #0d1b2a;
    padding: 18px;
    color: white;
    font-size: 26px;
    font-weight: bold;
}
.search-bar {
    margin-top: 10px;
}
</style>

<div class="navbar">🧥 DRIPT</div>
""", unsafe_allow_html=True)

# ----------------- SEARCH -----------------
st.text_input("Search for thrift deals…", "")

# ----------------- HERO BANNER -----------------
st.image(
    "https://i.imgur.com/eMKMn1b.jpeg",  # AI-generated main banner
    use_column_width=True
)

st.markdown("---")

# ----------------- CATEGORIES -----------------
st.subheader("🛍 Shop by Category")

cat1, cat2, cat3, cat4, cat5 = st.columns(5)

with cat1:
    st.image("https://i.imgur.com/nZ4H3DO.jpeg")  # AI image
    st.caption("Tops")

with cat2:
    st.image("https://i.imgur.com/8zodqzR.jpeg")  # AI image
    st.caption("Bottoms")

with cat3:
    st.image("https://i.imgur.com/u65hz4S.jpeg")  # AI image
    st.caption("Sneakers")

with cat4:
    st.image("https://i.imgur.com/Y2tWclW.jpeg")  # AI image
    st.caption("Accessories")

with cat5:
    st.image("https://i.imgur.com/F3Y5QaH.jpeg")  # AI image
    st.caption("Vintage")

st.markdown("---")

# ----------------- DEALS OF THE DAY -----------------
st.subheader("🔥 Deals of the Day")

d1, d2, d3 = st.columns(3)

with d1:
    st.image("https://i.imgur.com/K4n9Yf3.jpeg")  # AI image
    st.write("Oversized Denim Jacket – *₹749*")

with d2:
    st.image("https://i.imgur.com/SUoTrZ0.jpeg")  # AI image
    st.write("Retro Leather Bag – *₹499*")

with d3:
    st.image("https://i.imgur.com/XQ2pKAx.jpeg")  # AI image
    st.write("Chunky Sneakers – *₹799*")

st.markdown("---")

# ----------------- RECOMMENDED PRODUCTS -----------------
st.subheader("✨ Recommended for You")

r1, r2, r3, r4 = st.columns(4)

with r1:
    st.image("https://i.imgur.com/8NXEyZc.jpeg")  # AI image
    st.caption("Vintage Jacket – ₹899")

with r2:
    st.image("https://i.imgur.com/n0QdiqU.jpeg")  # AI image
    st.caption("Brown Leather Tote – ₹599")

with r3:
    st.image("https://i.imgur.com/3O3Cfn6.jpeg")  # AI image
    st.caption("Streetwear White Sneakers – ₹999")

with r4:
    st.image("https://i.imgur.com/2mtb3LO.jpeg")  # AI image
    st.caption("90s Retro Tee – ₹349")

st.markdown("---")

# ----------------- FOOTER -----------------
st.markdown("""
<div style='text-align:center; padding:20px; color:#555;'>
    © 2025 DRIPT · India’s Sustainable Fashion Marketplace
</div>
""", unsafe_allow_html=True)