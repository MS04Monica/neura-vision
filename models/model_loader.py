from transformers import BlipProcessor, BlipForConditionalGeneration
import streamlit as st


@st.cache_resource
def load_blip():
    """
    Loads the BLIP model and processor only once.
    Streamlit caches the model for faster performance.
    """

    processor = BlipProcessor.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    model = BlipForConditionalGeneration.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    model.eval()

    return processor, model