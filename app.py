import streamlit as st
from PIL import Image 
import requests
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
HF_TOKEN = os.getenv("HF_TOKEN")

st.title("AI Vehicle Content Generator")

st.write("Upload a vehicle image and generate marketing visuals.")

# upload image
uploaded_file=st.file_uploader(
    "Upload vehicle image",
    type=["jpg","jpeg","png"]
)

# environment selection

environment=st.selectbox(
    "Select Environment",
    [
        "Luxury Showroom",
        "City Road",
        "Mountain off-road",
        "Snow environment"
    ]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Vehicle Image", use_container_width=True)
    if st.button("Generate Marketing Visuals"):
        with st.spinner("Generating AI content..."):
            prompt = f"""
Create a realistic premium automobile advertisement using the SAME uploaded white Toyota Corolla sedan.

STRICT REQUIREMENTS:
- Preserve the exact same Toyota Corolla design
- Keep original white color
- Keep same front-left viewing angle
- Keep same wheel design and headlights
- Maintain same vehicle proportions and body shape
- Maintain similar car position and size
- Do not generate SUV or sports car
- Only replace the background with a realistic {environment}
- Add cinematic lighting and reflections
- Professional car advertisement style
- Ultra realistic
"""
            API_URL = (
    "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"
)
            headers={
                "Authorization": f"Bearer {HF_TOKEN}"
            }
            response=requests.post(
                API_URL,
                headers=headers,
                json={
                    "inputs":prompt,
                })
            if response.status_code==200:
                st.image(
                    response.content,
                    caption="Generated Marketing Image"
                )
            else:
                st.error("Image generation failed")
                st.write(response.text)    
                
            

    