import streamlit as st
import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image
from theme import setup_page, render_nav, page_header, section, empty_state, xray_card, meta_strip, footer

setup_page("X-Ray Analyser — MediAI", "🩺")
render_nav()


@st.cache_resource
def load_model():
    m = models.resnet18(weights=None)
    m.fc = nn.Linear(m.fc.in_features, 2)
    m.load_state_dict(torch.load("models/saved/xray_model.pth", map_location="cpu", weights_only=True))
    m.eval()
    return m


model = load_model()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

page_header("🩺", "Chest X-Ray Analyser", "Upload a chest X-ray and the model will look for signs of pneumonia.")
meta_strip(["ResNet18 transfer learning", "5,216 training images", "90% test accuracy"])

left, right = st.columns(2, gap="large")

with left:
    with st.container(key="panel_upload"):
        section("Upload")
        uploaded = st.file_uploader("X-ray image", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
        if uploaded:
            image = Image.open(uploaded).convert("RGB")
            st.image(image, caption="Uploaded X-ray")
        else:
            empty_state("🫁", "Drop a JPG or PNG chest X-ray above.")

with right:
    with st.container(key="panel_result"):
        section("Analysis")
        if uploaded:
            with st.spinner("Analysing X-ray..."):
                with torch.no_grad():
                    probs = torch.softmax(model(transform(image).unsqueeze(0)), dim=1)[0]
            xray_card(int(probs.argmax()), probs[0].item(), probs[1].item())
        else:
            empty_state("🩺", "Upload an image to see the analysis here.")

footer()