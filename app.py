import streamlit as st
from PIL import Image

from models.caption_generator import CaptionGenerator

st.set_page_config(
    page_title="Neura Vision AI 2.0",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Neura Vision AI 2.0")

uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Generate Caption"):

        with st.spinner("BLIP is analyzing the image..."):

            generator = CaptionGenerator()

            caption = generator.generate_caption(image)

        st.success("Caption Generated!")

        st.write(caption)