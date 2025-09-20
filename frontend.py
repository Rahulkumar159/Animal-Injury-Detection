import streamlit as st
import requests

st.set_page_config(page_title="Animal Injury Detection", page_icon="🐾")
st.title("🐾 Animal Injury Detection AI Prototype")

uploaded_file = st.file_uploader("Upload an animal photo", type=["jpg", "png", "jpeg"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    if st.button("Detect Injury"):
        response = requests.post(
            "http://127.0.0.1:5000/detect",
            files={"file": uploaded_file.getvalue()}
        )
        st.subheader("🔍 Detection Result")
        st.json(response.json())

st.markdown("---")
if st.button("📍 Find Nearby NGO/Vet"):
    st.write("[Open Google Maps](https://www.google.com/maps/search/veterinary+near+me/)")
