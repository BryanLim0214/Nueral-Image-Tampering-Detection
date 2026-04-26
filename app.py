import streamlit as st
import numpy as np
from PIL import Image
import tensorflow as tf
import os
import json

# Set Page Config for a professional look
st.set_page_config(
    page_title="Neural Image Forensics | Lim & Popoola",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #0047AB;
        color: white;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    h1 {
        color: #0047AB;
    }
</style>
""", unsafe_allow_html=True)

# Load models and data into session state
if 'model' not in st.session_state:
    with st.spinner("Loading Neural Network..."):
        st.session_state.model = tf.keras.models.load_model('models/cnn_model.keras')
model = st.session_state.model

if 'metrics' not in st.session_state:
    with open('results/metrics.json', 'r') as f:
        st.session_state.metrics = json.load(f)
metrics = st.session_state.metrics

# --- Sidebar ---
st.sidebar.image("https://www.commonwealthfund.org/sites/default/files/styles/custom_ratio_large_16_9/public/2023-01/Investigative_Report_Data_Sharing_Forensics_1200x675.png?itok=z_zY-6x0", use_container_width=True)
st.sidebar.title("Digital Forensics UI")
st.sidebar.markdown("**Project 3: Image Tampering**")
st.sidebar.markdown("---")
page = st.sidebar.radio("Presentation Steps", ["1. Project Overview", "2. Data Exploration", "3. Model Evaluation", "4. Live Demo"])

st.sidebar.markdown("---")
st.sidebar.info("Developed by: Panhapiseth Lim & Halimat Popoola")

# --- Main App Logic ---

if page == "1. Project Overview":
    st.title("🔍 Project Overview: Neural Image Tampering Detection")
    st.subheader("Final Project - Dr. Khan")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### The Forensic Mission
        Digital media manipulation has become increasingly sophisticated. In forensic triage, identifying tampered images rapidly is critical to establishing the integrity of digital evidence. 
        
        Our goal was to create an **automated filter** that uses Deep Learning to:
        1. **Detect Artifacts:** Find microscopic inconsistencies (noise, resampling, copy-move) that humans cannot see.
        2. **Speed up Triage:** Allow investigators to prioritize thousands of files in seconds.
        3. **Ensure Accuracy:** Provide high-precision results to prevent false accusations.
        
        ### Our Methodology
        We moved through three critical phases:
        - **Synthetic Generation:** Creating a ground-truth dataset of 1,000 images at 224x224 resolution.
        - **Model Training:** Comparing a Random Forest baseline against a Custom Convolutional Neural Network (CNN).
        - **Validation:** Testing on blind data to verify detection power.
        """)
    
    with col2:
        st.success("**Project Status:** Complete & Verified")
        st.metric("Dataset Size", "1,000 Images")
        st.metric("Target Resolution", "224 x 224")
        st.metric("CNN Precision", "97.9%")

elif page == "2. Data Exploration":
    st.title("🖼️ Forensic Dataset Exploration")
    st.markdown("To teach the AI, we generated two classes of images with specific forensic traits.")
    
    tab1, tab2 = st.tabs(["Authentic Images", "Manipulated Images"])
    
    with tab1:
        st.subheader("Authentic Images (The Control)")
        st.write("These images represent unmodified evidence with consistent statistical distributions.")
        auth_dir = "dataset/authentic"
        if os.path.exists(auth_dir):
            images = [f for f in os.listdir(auth_dir) if f.endswith('.png')][:6]
            cols = st.columns(3)
            for i, img_name in enumerate(images):
                img = Image.open(os.path.join(auth_dir, img_name))
                cols[i % 3].image(img, caption=f"Authentic {i+1}", use_container_width=True)

    with tab2:
        st.subheader("Manipulated Images (The Evidence)")
        st.write("These images contain 'Copy-Move' forgeries or localized 'Noise Injection' artifacts.")
        manip_dir = "dataset/manipulated"
        if os.path.exists(manip_dir):
            images = [f for f in os.listdir(manip_dir) if f.endswith('.png')][:6]
            cols = st.columns(3)
            for i, img_name in enumerate(images):
                img = Image.open(os.path.join(manip_dir, img_name))
                cols[i % 3].image(img, caption=f"Tampered {i+1}", use_container_width=True)

elif page == "3. Model Evaluation":
    st.title("📊 Forensic Model Performance")
    st.markdown("We compared our Neural Network against a classical Random Forest baseline.")
    
    # Metrics Row
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CNN Accuracy", f"{metrics['CNN']['Accuracy']:.1%}")
    c2.metric("CNN Precision", f"{metrics['CNN']['Precision']:.1%}")
    c3.metric("CNN ROC-AUC", f"{metrics['CNN']['ROC-AUC']:.2f}")
    c4.metric("CNN F1-Score", f"{metrics['CNN']['F1']:.2f}")

    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Baseline: Random Forest")
        st.write("The classical model struggles to detect spatial anomalies.")
        st.image("results/rf_cm.png", caption="RF Confusion Matrix", use_container_width=True)
        st.image("results/rf_roc.png", caption="RF ROC Curve", use_container_width=True)
        
    with col2:
        st.subheader("Advanced: Custom CNN")
        st.write("The Deep Learning model captures invisible forensic artifacts.")
        st.image("results/cnn_cm.png", caption="CNN Confusion Matrix", use_container_width=True)
        st.image("results/cnn_roc.png", caption="CNN ROC Curve", use_container_width=True)
    
    st.markdown("### Key Insight")
    st.info("""
    **Observation:** The CNN achieved a Precision of **97.9%**. 
    In forensics, this is vital because it means the model generates almost **zero false positives**. 
    Investigators can trust that any image flagged as 'Manipulated' truly contains artifacts of tampering.
    """)

elif page == "4. Live Demo":
    st.title("⚡ Live Forensic Triage Demo")
    st.markdown("Upload a file or use a presentation preset to test the model.")
    
    # Preset selection
    st.subheader("Presentation Presets")
    p1, p2 = st.columns(2)
    
    if 'demo_img_path' not in st.session_state:
        st.session_state.demo_img_path = None
        
    with p1:
        if st.button("Load Authentic (auth_10.png)"):
            st.session_state.demo_img_path = "dataset/authentic/auth_10.png"
    with p2:
        if st.button("Load Tampered (manip_504.png)"):
            st.session_state.demo_img_path = "dataset/manipulated/manip_504.png"
            
    st.markdown("---")
    
    # Upload section
    uploaded_file = st.file_uploader("Upload an Image to Analyze", type=["jpg", "png", "jpeg"])
    
    img = None
    if uploaded_file is not None:
        img = Image.open(uploaded_file).convert('RGB')
        st.session_state.demo_img_path = None
    elif st.session_state.demo_img_path is not None:
        img = Image.open(st.session_state.demo_img_path).convert('RGB')
    
    if img is not None:
        c_left, c_right = st.columns([1, 1])
        with c_left:
            st.image(img, caption="Input Image", width=400)
            
        with c_right:
            if st.button("RUN FORENSIC ANALYSIS", type="primary"):
                with st.spinner("Analyzing microscopic pixel artifacts..."):
                    # Preprocess
                    img_resized = img.resize((224, 224))
                    img_array = np.array(img_resized) / 255.0
                    img_array = np.expand_dims(img_array, axis=0)
                    
                    # Predict
                    prediction_prob = model.predict(img_array)[0][0]
                    
                    st.markdown("### Analysis Result")
                    if prediction_prob > 0.5:
                        st.error(f"⚠️ **MANIPULATED**")
                        st.write(f"Confidence: **{prediction_prob:.2%}**")
                        st.warning("Forensic artifacts detected. This image shows signs of localized tampering.")
                    else:
                        st.success(f"✅ **AUTHENTIC**")
                        st.write(f"Confidence: **{(1 - prediction_prob):.2%}**")
                        st.write("No forensic manipulation artifacts were detected.")
                    
                    st.progress(float(prediction_prob), text="Tampering Probability")
