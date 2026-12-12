import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Shiva Ladies Boutique", page_icon="👗", layout="wide")
ROOT = Path(__file__).parent
IMG = ROOT / "images"

st.markdown("""
<style>
.main {background:#fffaf7;}
.hero {padding:28px;border-radius:18px;background:linear-gradient(120deg,#5b2333,#a23e48);color:white;}
.hero h1 {color:white;margin-bottom:6px;}
.offer {padding:18px;border-radius:14px;background:#fff0e8;border:1px solid #f0d4c7;}
.small-note {color:#806b63;font-size:13px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>👗 SHIVA LADIES BOUTIQUE</h1><p>Your Style, Your Story — Designer Wear for Every Occasion</p></div>', unsafe_allow_html=True)
st.write("")
st.subheader("✨ Christmas & New Year Specials")
c1,c2,c3=st.columns(3)
with c1:
    st.markdown('<div class="offer"><h3>🎄 Christmas Special</h3><h2>20% OFF</h2><p>On selected party-wear collections</p></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="offer"><h3>🎉 New Year Offer</h3><h2>Buy 2, Get 1</h2><p>On selected accessories</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="offer"><h3>💖 Bridal Booking</h3><h2>Free Consultation</h2><p>For bridal and reception styling</p></div>', unsafe_allow_html=True)
st.caption("Offers shown are sample promotions. Update the offer terms and prices before publishing.")

st.subheader("Our Ladies Wear Services")
services = [
    ("Bridal Wear", "Bridal lehengas, bridal gowns and customised wedding outfits."),
    ("Gown Collection & Rental", "Party gowns, evening gowns and bridal gowns available for purchase or rental."),
    ("Designer Blouse Stitching", "Custom blouse stitching, sleeve designs, neck patterns and embellishments."),
    ("Saree & Saree Draping", "Saree collections, fall/pico and styling support."),
    ("Anarkali & Kurti Collections", "Festive, casual and occasion wear."),
    ("Customised Stitching", "Made-to-measure dresses based on your style and measurements."),
    ("Alterations", "Fitting changes and finishing for selected garments."),
    ("Party & Reception Wear", "Engagement, reception and celebration outfits.")
]
cols = st.columns(2)
for idx,(name,desc) in enumerate(services):
    with cols[idx%2]:
        st.markdown(f"**{name}**  \n{desc}")

st.subheader("👚 Sample Designs")
files = sorted([f for f in IMG.glob("*.png") if not f.name.startswith("design_")])


if files:
    for start in range(0,len(files),3):
        row=st.columns(3)
        for col,path in zip(row,files[start:start+3]):
            with col:
                st.image(str(path), use_container_width=True)
                st.caption(path.stem.replace("_"," ").title())
else:
    st.info("Add PNG or JPG images to the images folder.")

st.subheader("📩 Book an Enquiry")
with st.form("enquiry"):
    customer = st.text_input("Your Name")
    choice = st.selectbox("Interested In", [s[0] for s in services])
    booking = st.radio("Requirement", ["Purchase", "Rental", "Stitching / Custom Order"], horizontal=True)
    occasion = st.selectbox("Occasion", ["Wedding", "Reception", "Party", "Festival", "Casual", "Other"])
    details = st.text_area("Design or order details (optional)")
    submitted = st.form_submit_button("Submit Enquiry")
    if submitted:
        if customer.strip():
            st.success("Thank you! Your enquiry details are shown below. Please contact us through your preferred social media DM to complete booking.")
            st.write({"Name":customer, "Service":choice, "Requirement":booking, "Occasion":occasion, "Details":details})
        else:
            st.warning("Please enter your name.")
st.info("No mobile number is displayed. Add your Instagram/Facebook/WhatsApp business link here before deployment if you want customers to contact you.")
st.caption("© 2026 Shiva Ladies Boutique")
