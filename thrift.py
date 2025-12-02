import streamlit as st
from PIL import Image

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
</style>

<div class="navbar">🧥 DRIPT</div>
""", unsafe_allow_html=True)

# ----------------- SEARCH -----------------
st.text_input("Search for thrift deals…", "")

# ----------------- HERO BANNER -----------------
banner = st.file_uploader("Upload Hero Banner", type=["jpg", "jpeg", "png"])
if banner:
    st.image(banner, use_column_width=True)
else:
    st.image("https://i.imgur.com/eMKMn1b.jpeg", use_column_width=True)

st.markdown("---")

# ----------------- CATEGORIES -----------------
st.subheader("🛍 Shop by Category")

cat1, cat2, cat3, cat4, cat5 = st.columns(5)

with cat1:
    up1 = st.file_uploader("Tops", type=["jpg","png","jpeg"], key="c1")
    st.image(up1 if up1 else "c:\dript-app\images\tops.jpg")
    st.caption("Tops")

with cat2:
    up2 = st.file_uploader("Bottoms", type=["jpg","png","jpeg"], key="c2")
    st.image(up2 if up2 else "https://i.imgur.com/8zodqzR.jpeg")
    st.caption("Bottoms")

with cat3:
    up3 = st.file_uploader("Sneakers", type=["jpg","png","jpeg"], key="c3")
    st.image(up3 if up3 else "https://i.imgur.com/u65hz4S.jpeg")
    st.caption("Sneakers")

with cat4:
    up4 = st.file_uploader("Accessories", type=["jpg","png","jpeg"], key="c4")
    st.image(up4 if up4 else "https://i.imgur.com/Y2tWclW.jpeg")
    st.caption("Accessories")

with cat5:
    up5 = st.file_uploader("Vintage", type=["jpg","png","jpeg"], key="c5")
    st.image(up5 if up5 else "https://i.imgur.com/F3Y5QaH.jpeg")
    st.caption("Vintage")

st.markdown("---")

# ----------------- DEALS OF THE DAY -----------------
st.subheader("🔥 Deals of the Day")

d1, d2, d3 = st.columns(3)

with d1:
    dd1 = st.file_uploader("Deal 1", type=["jpg","png","jpeg"], key="d1")
    st.image(dd1 if dd1 else "https://i.imgur.com/K4n9Yf3.jpeg")
    st.write("Oversized Denim Jacket – *₹749*")

with d2:
    dd2 = st.file_uploader("Deal 2", type=["jpg","png","jpeg"], key="d2")
    st.image(dd2 if dd2 else "https://i.imgur.com/SUoTrZ0.jpeg")
    st.write("Retro Leather Bag – *₹499*")

with d3:
    dd3 = st.file_uploader("Deal 3", type=["jpg","png","jpeg"], key="d3")
    st.image(dd3 if dd3 else "https://i.imgur.com/XQ2pKAx.jpeg")
    st.write("Chunky Sneakers – *₹799*")

st.markdown("---")

# ----------------- RECOMMENDED PRODUCTS -----------------
st.subheader("✨ Recommended for You")

r1, r2, r3, r4 = st.columns(4)

with r1:
    rr1 = st.file_uploader("Rec 1", type=["jpg","png","jpeg"], key="r1")
    st.image(rr1 if rr1 else "https://i.imgur.com/8NXEyZc.jpeg")
    st.caption("Vintage Jacket – ₹899")

with r2:
    rr2 = st.file_uploader("Rec 2", type=["jpg","png","jpeg"], key="r2")
    st.image(rr2 if rr2 else "https://i.imgur.com/n0QdiqU.jpeg")
    st.caption("Brown Leather Tote – ₹599")

with r3:
    rr3 = st.file_uploader("Rec 3", type=["jpg","png","jpeg"], key="r3")
    st.image(rr3 if rr3 else "https://i.imgur.com/3O3Cfn6.jpeg")
    st.caption("Streetwear White Sneakers – ₹999")

with r4:
    rr4 = st.file_uploader("Rec 4", type=["jpg","png","jpeg"], key="r4")
    st.image(rr4 if rr4 else "https://i.imgur.com/2mtb3LO.jpeg")
    st.caption("90s Retro Tee – ₹349")

st.markdown("---")

# ----------------- FOOTER -----------------
st.markdown("""
<div style='text-align:center; padding:20px; color:#555;'>
    © 2025 DRIPT · India’s Sustainable Fashion Marketplace
</div>
""", unsafe_allow_html=True)
