import streamlit as st
import requests
from PIL import Image
import re
import base64
from predict_d import predict_d
from predict_c import predict_c
from io import BytesIO
import subprocess
import os

# Page Configuration
st.set_page_config(
    page_title="Dermatology Diagnostic System - Shushrut AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Force cache clear for CSS updates
if 'css_version' not in st.session_state:
    st.session_state.css_version = 1
def get_image_base64(path):
    try:
        with open(path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        return None

# Try to find the logo file
logo_path = None
possible_paths = [
    "reve.png",
    "C:/Users/DELL/Downloads/reve.png",
    os.path.join(os.path.dirname(__file__), "reve.png")
]
for path in possible_paths:
    if os.path.exists(path):
        logo_path = path
        break

image_base64 = get_image_base64(logo_path) if logo_path else None
# Custom CSS with Professional Medical Design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Roboto:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles - Professional Black & White Theme */
    .stApp {
        background: #0a0a0a;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        color: #ffffff;
    }
    
    /* Sidebar - Refined Professional */
    [data-testid="stSidebar"] {
        background: #0f0f0f;
        border-right: 1px solid #1a1a1a;
    }
    
    [data-testid="stSidebar"] * {
        color: #cccccc !important;
    }
    
    /* SUPER AGGRESSIVE SIDEBAR TOGGLE BUTTON FIX */
    /* Target all possible toggle button selectors */
    button[kind="header"],
    button[data-testid="baseButton-header"],
    button[data-testid="stSidebarNavButton"],
    [data-testid="collapsedControl"],
    .css-1dp5vir,
    .css-1kyxreq {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
        background: #FF4B4B !important;
        color: #ffffff !important;
        border: 3px solid #FF4B4B !important;
        border-radius: 8px !important;
        padding: 1rem !important;
        width: 50px !important;
        height: 50px !important;
        position: fixed !important;
        top: 10px !important;
        left: 10px !important;
        z-index: 9999999 !important;
        box-shadow: 0 8px 24px rgba(255, 75, 75, 0.6) !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
    }
    
    button[kind="header"]:hover,
    button[data-testid="baseButton-header"]:hover,
    [data-testid="collapsedControl"]:hover {
        background: #ff6b6b !important;
        transform: scale(1.15) !important;
        box-shadow: 0 12px 32px rgba(255, 75, 75, 0.8) !important;
    }
    
    button[kind="header"] svg,
    button[data-testid="baseButton-header"] svg,
    [data-testid="collapsedControl"] svg {
        fill: #ffffff !important;
        color: #ffffff !important;
        width: 24px !important;
        height: 24px !important;
    }
    
    /* Force sidebar control to be visible */
    .css-1dp5vir, .css-1kyxreq, .css-163ttbj {
        display: block !important;
    }
    
    /* Additional force for collapsed state */
    section[data-testid="stSidebar"][aria-expanded="false"] ~ div button[kind="header"],
    section[data-testid="stSidebar"][aria-expanded="false"] ~ * [data-testid="collapsedControl"] {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
    }
    
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #ffffff !important;
        font-weight: 600 !important;
        border-bottom: 1px solid #2a2a2a;
        padding-bottom: 0.5rem;
        font-size: 0.9rem !important;
        letter-spacing: 1px !important;
    }
    
    /* Main Content Wrapper */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Professional Header - Cleaner */
    .medical-header {
        background: #0a0a0a !important;
        padding: 2rem 2rem;
        border-radius: 0;
        margin: -2rem -3rem 1.5rem -3rem;
        border-bottom: 2px solid #333333;
    }
    
    .medical-header h1 {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
        font-family: 'Roboto', sans-serif;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    
    .medical-header p {
        color: #999999;
        font-size: 0.95rem;
        margin: 0.5rem 0 0 0;
        font-weight: 400;
        letter-spacing: 0.5px;
    }
    
    /* Section Cards - Refined */
    .section-card {
        background: #0f0f0f;
        border: 1px solid #2a2a2a;
        border-radius: 6px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: none;
    }
    
    .section-title {
        color: #ffffff;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.75rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid #333333;
        letter-spacing: 0.5px;
    }
    
    /* File Uploader - Minimalist */
    .stFileUploader {
        background: #0f0f0f !important;
        border: 1px dashed #333333 !important;
        border-radius: 6px !important;
        padding: 1.5rem !important;
    }
    
    .stFileUploader:hover {
        border-color: #666666 !important;
        background: #1a1a1a !important;
    }
    
    .stFileUploader label {
        color: #cccccc !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
    }
    
    .stFileUploader button {
        background: #ffffff !important;
        color: #0a0a0a !important;
        border: none !important;
        border-radius: 4px !important;
        padding: 0.5rem 1.25rem !important;
        font-weight: 600 !important;
        font-size: 0.875rem !important;
    }
    
    .stFileUploader button:hover {
        background: #e0e0e0 !important;
    }
    
    .stFileUploader small, .stFileUploader span {
        color: #999999 !important;
        font-size: 0.85rem !important;
    }
    
    /* Buttons - Clean Professional Style */
    .stButton > button {
        background: #ffffff !important;
        color: #0a0a0a !important;
        border: 2px solid #ffffff !important;
        border-radius: 6px !important;
        padding: 0.875rem 2rem !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        text-transform: uppercase !important;
        letter-spacing: 1.5px !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
        margin: 1rem 0 !important;
        box-shadow: none !important;
    }
    
    .stButton > button:hover {
        background: #e0e0e0 !important;
        color: #000000 !important;
        transform: translateY(-1px) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0px) !important;
    }
    
    /* Radio Buttons - Clean Professional Style */
    .stRadio {
        background: transparent !important;
        padding: 0 !important;
    }
    
    .stRadio > label {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        margin-bottom: 0.75rem !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }
    
    .stRadio > div {
        display: flex !important;
        flex-direction: column !important;
        gap: 0.5rem !important;
    }
    
    .stRadio > div > label {
        background: #ffffff !important;
        color: #0a0a0a !important;
        border: 1px solid #e0e0e0 !important;
        border-radius: 6px !important;
        padding: 1.25rem 1.5rem !important;
        margin: 0.25rem 0 !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.2) !important;
        text-align: center !important;
    }
    
    .stRadio > div > label:hover {
        background: #f5f5f5 !important;
        border-color: #cccccc !important;
        box-shadow: 0 2px 6px rgba(0,0,0,0.3) !important;
    }
    
    .stRadio > div > label[data-baseweb="radio"] {
        background: #0a0a0a !important;
        color: #ffffff !important;
        border-color: #0a0a0a !important;
        font-weight: 700 !important;
        box-shadow: 0 2px 8px rgba(255,255,255,0.2) !important;
    }
    
    /* Force text color in radio buttons */
    .stRadio > div > label > div:first-child {
        display: none !important;
    }
    
    .stRadio > div > label > div,
    .stRadio > div > label span,
    .stRadio > div > label p,
    .stRadio > div > label * {
        color: #0a0a0a !important;
        opacity: 1 !important;
        font-weight: 700 !important;
    }
    
    .stRadio > div > label[data-baseweb="radio"] > div,
    .stRadio > div > label[data-baseweb="radio"] span,
    .stRadio > div > label[data-baseweb="radio"] p,
    .stRadio > div > label[data-baseweb="radio"] * {
        color: #ffffff !important;
        opacity: 1 !important;
        font-weight: 700 !important;
    }
    
    /* Results Cards */
    .result-card {
        background: #1a1a1a;
        border: 1px solid #2a2a2a;
        border-left: 4px solid #ffffff;
        border-radius: 4px;
        padding: 1.5rem;
        margin: 1rem 0;
        color: #e0e0e0;
    }
    
    .result-card h3 {
        color: #ffffff;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.75rem;
    }
    
    /* Expanders - Professional Style */
    .streamlit-expanderHeader {
        background: #1a1a1a !important;
        border: 1px solid #2a2a2a !important;
        border-radius: 4px !important;
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    .streamlit-expanderHeader:hover {
        background: #222222 !important;
        border-color: #404040 !important;
    }
    
    .streamlit-expanderContent {
        background: #1a1a1a !important;
        border: 1px solid #2a2a2a !important;
        border-top: none !important;
        color: #e0e0e0 !important;
    }
    
    /* Success/Info/Error Messages */
    .stSuccess {
        background: #1a2e1a !important;
        border-left: 4px solid #4caf50 !important;
        color: #a5d6a7 !important;
    }
    
    .stInfo {
        background: #1a1a2e !important;
        border-left: 4px solid #ffffff !important;
        color: #b0b0b0 !important;
    }
    
    .stError {
        background: #2e1a1a !important;
        border-left: 4px solid #f44336 !important;
        color: #ef9a9a !important;
    }
    
    /* Progress Bars */
    .stProgress > div > div {
        background-color: #ffffff !important;
    }
    
    /* Severity Indicators */
    .severity-high {
        color: #ff4444 !important;
        font-weight: 700 !important;
    }
    
    .severity-medium {
        color: #ffaa00 !important;
        font-weight: 700 !important;
    }
    
    .severity-low {
        color: #44ff44 !important;
        font-weight: 700 !important;
    }
    
    /* Remove Default Streamlit Styling */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Force black background on all containers */
    [data-testid="stHeader"] {
        background: #0a0a0a !important;
    }
    
    [data-testid="stToolbar"] {
        background: #0a0a0a !important;
    }
    
    .main > div {
        background: #0a0a0a !important;
    }
    
    section[data-testid="stSidebar"] > div {
        background: #1a1a1a !important;
    }
    
    /* Text Colors */
    .stMarkdown {
        color: #e0e0e0 !important;
    }
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #ffffff !important;
    }
    
    /* Sidebar Elements */
    [data-testid="stSidebar"] .stMarkdown {
        color: #e0e0e0 !important;
    }
    
    /* Image Styling - Enhanced with Hover Effect */
    img {
        border: 2px solid #404040;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.6);
        transition: all 0.3s ease;
    }
    
    img:hover {
        border-color: #606060;
        box-shadow: 0 8px 30px rgba(255, 255, 255, 0.1);
        transform: scale(1.01);
    }
    
    /* Caption Text */
    .stImage > div {
        color: #b0b0b0 !important;
    }
    
    /* Columns */
    [data-testid="column"] {
        padding: 0.5rem;
    }
    
    /* Spinner - Enhanced Animation */
    .stSpinner > div {
        border-color: rgba(255, 255, 255, 0.15) !important;
        border-top-color: #ffffff !important;
        border-width: 3px !important;
        animation: spinner-pulse 1.5s ease-in-out infinite !important;
    }
    
    @keyframes spinner-pulse {
        0%, 100% {
            box-shadow: 0 0 0 0 rgba(255, 255, 255, 0.7);
        }
        50% {
            box-shadow: 0 0 20px 10px rgba(255, 255, 255, 0);
        }
    }
    
    /* Loading Text Animation */
    .stSpinner + div {
        animation: fade-pulse 2s ease-in-out infinite !important;
    }
    
    @keyframes fade-pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.6;
        }
    }
    
    /* Camera Input */
    .stCameraInput {
        background: #1a1a1a !important;
        border: 2px solid #404040 !important;
        border-radius: 8px !important;
    }
    
    /* Divider */
    hr {
        border-color: #2a2a2a !important;
        margin: 1.5rem 0 !important;
    }
    
    /* Force visible text in all elements */
    .stRadio label div,
    .stRadio label span,
    .stRadio label p,
    [data-testid="stMarkdownContainer"] {
        opacity: 1 !important;
    }
</style>

<script>
    // Create custom sidebar toggle button if Streamlit's is missing
    function ensureSidebarToggle() {
        if (!document.querySelector('.sidebar-toggle-custom')) {
            const toggleBtn = document.createElement('button');
            toggleBtn.className = 'sidebar-toggle-custom';
            toggleBtn.innerHTML = '☰';
            toggleBtn.style.cssText = `
                position: fixed;
                top: 10px;
                left: 10px;
                z-index: 9999999;
                background: #FF4B4B;
                color: white;
                border: 3px solid #FF4B4B;
                border-radius: 8px;
                width: 50px;
                height: 50px;
                font-size: 24px;
                cursor: pointer;
                box-shadow: 0 8px 24px rgba(255, 75, 75, 0.6);
                display: flex;
                align-items: center;
                justify-content: center;
                transition: all 0.3s ease;
            `;
            
            toggleBtn.onmouseover = () => {
                toggleBtn.style.background = '#ff6b6b';
                toggleBtn.style.transform = 'scale(1.15)';
            };
            toggleBtn.onmouseout = () => {
                toggleBtn.style.background = '#FF4B4B';
                toggleBtn.style.transform = 'scale(1)';
            };
            
            toggleBtn.onclick = () => {
                const sidebar = document.querySelector('[data-testid="stSidebar"]');
                if (sidebar) {
                    const isCollapsed = sidebar.getAttribute('aria-expanded') === 'false';
                    sidebar.setAttribute('aria-expanded', isCollapsed ? 'true' : 'false');
                    
                    // Try to find and click the native Streamlit toggle
                    const nativeToggle = document.querySelector('button[kind="header"]');
                    if (nativeToggle) {
                        nativeToggle.click();
                    }
                }
            };
            
            document.body.appendChild(toggleBtn);
        }
    }
    
    // Run on page load and after any Streamlit updates
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', ensureSidebarToggle);
    } else {
        ensureSidebarToggle();
    }
    
    // Re-check periodically in case Streamlit removes it
    setInterval(ensureSidebarToggle, 1000);
</script>
""", unsafe_allow_html=True)

# Sidebar with Professional Logo
with st.sidebar:
        if image_base64:
            st.markdown(f"""
    <div class="logo-container">
        <div class="custom-logo">
            <img src="data:image/png;base64,{image_base64}" alt="Shushrut AI Logo" />
        </div>
    </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style="text-align: center; margin: 1.5rem 0;">
            <h2 style="color: #ffffff; font-weight: 700; font-size: 2rem; margin: 0; letter-spacing: 3px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">शुश्रुत</h2>
            <h3 style="color: #ffffff; font-weight: 600; font-size: 1.4rem; margin: 0.3rem 0 0 0; letter-spacing: 2px;">SHUSHRUT AI</h3>
            <p style="color: #b0b0b0; font-size: 0.85rem; margin: 0.5rem 0; font-weight: 300; letter-spacing: 1px;">DERMATOLOGY DIAGNOSTIC PLATFORM</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### IMAGE ACQUISITION")
        st.markdown("<br>", unsafe_allow_html=True)
        
        input_method = st.radio(
            "Select acquisition method:", 
            ["Upload Image", "Live Camera", "Dermatoscope"],
            horizontal=False,
            label_visibility="collapsed"
        )
    



# Clean duplicate report function
def clean_report_content(report_text):
    parts = report_text.split("# Skin Disease Diagnosis Report")
    if len(parts) > 2:
        return "# Skin Disease Diagnosis Report" + parts[2]
    return report_text
def extract_float_from_string(s):
    match = re.search(r"[-+]?\d*\.\d+|\d+", s)
    return float(match.group()) if match else 10

# Professional Medical Header
st.markdown("""
<div class="medical-header">
    <h1>DERMATOLOGY DIAGNOSTIC SYSTEM</h1>
    <p>Advanced Computer-Aided Diagnostic Platform for Skin Condition Assessment</p>
</div>
""", unsafe_allow_html=True)

# Main Content Section
st.markdown("""
<div class="section-card">
    <h3 class="section-title">PATIENT IMAGE ACQUISITION</h3>
    <p style="color: #b0b0b0; margin-bottom: 1.5rem; line-height: 1.6;">
        Upload high-resolution dermatological images for diagnostic analysis. System accepts JPG, JPEG, and PNG formats. 
        Ensure proper lighting and focus for optimal results.
    </p>
</div>
""", unsafe_allow_html=True)



image = None
uploaded_file = None

# Create two columns for input and preview
col1, col2 = st.columns([1, 1])

with col1:
    if input_method == "Upload Image":
        uploaded_file = st.file_uploader("Select image file", type=["jpg", "jpeg", "png"])
        image = Image.open(uploaded_file) if uploaded_file is not None else None
    
    elif input_method == "Live Camera":
        captured_file = st.camera_input("Capture image")
        if captured_file is not None:
            # Store the captured file properly
            uploaded_file = captured_file
            try:
                image = Image.open(captured_file)
                st.success("Image captured successfully!")
            except Exception as e:
                st.error(f"Error loading captured image: {str(e)}")
                uploaded_file = None
                image = None

    elif input_method == "Dermatoscope":
        st.info("Connect your dermatoscope device to capture high-resolution images")
        if st.button("Launch Dermatoscope Capture", key="launch_dermatoscope"):
            subprocess.run(["python", "cap.py"])  
            uploaded_file_path = r"C:\Users\DELL\OneDrive\CodeDB\Project\PY_ML_DL_GenAI\Skin_Cancer\usb_microscope_capture.jpg"
            import io
            with open(uploaded_file_path, "rb") as f:
                file_bytes = f.read()
                u_file = io.BytesIO(file_bytes)
                image = Image.open(u_file) if u_file is not None else None
                if image:
                    desired_height = 300
                    aspect_ratio = image.width / image.height
                    new_width = int(desired_height * aspect_ratio)
                    resized_image = image.resize((new_width, desired_height))
                    st.image(resized_image, caption="Captured Image")
        st.markdown("**Note:** Upload the captured image from: `Skin_Cancer/usb_microscope_capture.jpg`")
        uploaded_file = st.file_uploader("Select captured image", type=["jpg", "jpeg", "png"], key="dermatoscope_upload")        
        image = Image.open(uploaded_file) if uploaded_file is not None else None

with col2:
    if uploaded_file is not None and image is not None:
        st.markdown("""
        <div style="padding: 1rem; background: #1a1a1a; border-radius: 8px; border: 2px solid #2a2a2a; margin-bottom: 1rem;">
            <h4 style="color: #ffffff; margin: 0; font-size: 1rem; font-weight: 600;">IMAGE PREVIEW</h4>
        </div>
        """, unsafe_allow_html=True)
        desired_height = 300
        aspect_ratio = image.width / image.height
        new_width = int(desired_height * aspect_ratio)
        resized_image = image.resize((new_width, desired_height))
        st.image(resized_image, use_container_width=True)
        st.caption(f"Resolution: {image.size[0]} × {image.size[1]} pixels")
    else:
        st.markdown("""
        <div style="padding: 3rem; background: #1a1a1a; border-radius: 12px; border: 2px dashed #303030; text-align: center; min-height: 350px; display: flex; flex-direction: column; justify-content: center; align-items: center;">
            <p style="color: #505050; margin-top: 2rem; font-size: 1.1rem; font-weight: 500;">Awaiting Image Input</p>
            <p style="color: #404040; margin-top: 0.5rem; font-size: 0.9rem;">Select an acquisition method to begin diagnostic analysis</p>
        </div>
        """, unsafe_allow_html=True)

# Add spacing
st.markdown("<br>", unsafe_allow_html=True)

print("Image uploaded successfully:", uploaded_file is not None, uploaded_file)

# Analysis Button - Centered
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    if uploaded_file is not None:
        analyze_button = st.button("RUN DIAGNOSTIC ANALYSIS", type="primary", use_container_width=True)
    else:
        analyze_button = None

if uploaded_file is not None and analyze_button:
    # Add visual separator
    st.markdown("---")
    st.markdown("### DIAGNOSTIC ANALYSIS RESULTS")
    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.spinner("Processing image through diagnostic models... This may take 30-60 seconds."):
        try:
            files = {"file": uploaded_file.getvalue()}
            from PIL import Image
            from io import BytesIO

            def analyze_image_predictions(file):
                    if isinstance(file, bytes):
                        contents = file
                    else:
                        contents = file.read()
                    image = Image.open(BytesIO(contents)).convert("RGB")

                    result_c = predict_c(image)
                    result_d = predict_d(image)

                    if result_c["confidence"] > result_d["confidence"]:
                        result_pred = result_c
                        minor_result = result_d
                    elif result_d["confidence"] > result_c["confidence"]:
                        result_pred = result_d
                        minor_result = result_c
                    else:
                        result_pred = result_c
                        minor_result = result_d

                    results = {
                        "primary": result_pred,
                        "secondary": minor_result
                    }
                    primary = results["primary"]
                    secondary = results["secondary"]
                    with st.sidebar:
                        st.markdown("---")
                        st.markdown("### MODEL PREDICTIONS")
                        st.markdown("<br>", unsafe_allow_html=True)
                        
                        st.markdown("**Primary Classification:**")
                        st.success(f"**{primary['class']}**")
                        st.progress(int(primary["confidence"] * 100))
                        st.caption(f"Confidence: {primary['confidence']:.1%}")
                        
                        st.markdown("<br>", unsafe_allow_html=True)
                        
                        st.markdown("**Secondary Classification:**")
                        st.info(f"**{secondary['class']}**")
                        st.progress(int(secondary["confidence"] * 100))
                        st.caption(f"Confidence: {secondary['confidence']:.1%}")
                        st.markdown("---")
                    
                
                    
            try:
                    analyze_image_predictions(uploaded_file.getvalue())
            except Exception as e:
                    st.error(f"Analysis error: {str(e)}")
            import time        
            start_time = time.time()
            response = requests.post("http://127.0.0.1:8000/predict", files=files)
            end_time = time.time()
            total_time = end_time - start_time
            st.caption(f"Processing completed in {total_time:.1f} seconds")
            
            if response.status_code == 200:
                results = response.json()
                cleaned_report = clean_report_content(results["report"])
                st.success("✓ Analysis completed successfully")
                
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("#### ASSESSMENT SUMMARY")

                col1, col2 = st.columns(2)
                with col1:
                    with st.expander("Initial Assessment", expanded=True):
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        verify_parts = results['verify'].strip('`').split(',')
                        st.write(f"**Classification:** {verify_parts[0]}")
                        confidence = verify_parts[1].replace('%', '')
                        x=extract_float_from_string(confidence)
                        conf_class = "severity-high" if x > 80 else "severity-medium" if x > 50 else "severity-low"
                        st.write(f"**Confidence Level:** <span class='{conf_class}'>{verify_parts[1]}</span>", unsafe_allow_html=True)
                        st.write(f"**Skin Type:** {verify_parts[2]}")
                        st.write(f"**Clinical Notes:** {verify_parts[3]}")
                        st.markdown('</div>', unsafe_allow_html=True)

                with col2:
                    with st.expander("Model Analysis", expanded=True):
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        pred_parts = results['prediction'].split(',')
                        st.write(f"**Condition:** {pred_parts[0]}")
                        confidence = pred_parts[1].replace('%', '')
                        y=extract_float_from_string(confidence)
                        conf_class = "severity-high" if y > 80 else "severity-medium" if y > 50 else "severity-low"
                        st.write(f"**Confidence:** <span class='{conf_class}'>{pred_parts[1]}</span>", unsafe_allow_html=True)
                        if len(pred_parts) > 2:
                            st.write(f"**Analysis:** {pred_parts[2]}")
                        st.markdown('</div>', unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("#### COMPREHENSIVE REPORT")
                with st.expander("View Full Diagnostic Report", expanded=True):
                    st.markdown('<div class="result-card">', unsafe_allow_html=True)
                    st.markdown(results["report"])
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                # API error - provide better feedback
                st.error("⚠️ **Service Response Error**")
                if response.status_code == 503:
                    st.warning("""
                    **The AI analysis service is currently overloaded.**
                    
                    This is due to high demand on Google's Gemini API. The diagnostic models are working correctly.
                    
                    **Options:**
                    - Wait 1-2 minutes and try again
                    - The local models have already analyzed your image (see sidebar)
                    - This is a temporary API limitation
                    """)
                else:
                    st.error(f"Error code: {response.status_code}")
                    st.info("Falling back to local model predictions...")
                
                # Fall back to local model predictions only
                from PIL import Image
                from io import BytesIO

                def analyze_image_predictions(file):
                    if isinstance(file, bytes):
                        contents = file
                    else:
                        contents = file.read()
                    image = Image.open(BytesIO(contents)).convert("RGB")

                    result_c = predict_c(image)
                    result_d = predict_d(image)

                    if result_c["confidence"] > result_d["confidence"]:
                        result_pred = result_c
                        minor_result = result_d
                    elif result_d["confidence"] > result_c["confidence"]:
                        result_pred = result_d
                        minor_result = result_c
                    else:
                        result_pred = result_c
                        minor_result = result_d

                    result = {
                        "primary": result_pred,
                        "secondary": minor_result
                    }
                    return result
                
                def display_results(results):
                    primary = results["primary"]
                    secondary = results["secondary"]
                    with st.sidebar:
                        st.markdown("## Prediction Results")
                        col1, col2 = st.columns(2)

                        with col1:
                            st.markdown("### Primary Prediction")
                            st.success(f"**{primary['class']}**")
                            st.progress(int(primary["confidence"] * 100))
                            st.markdown(f"**Confidence:** {primary['confidence']:.2%}")

                        with col2:
                            st.markdown("### Secondary Possibility")
                            st.info(f"**{secondary['class']}**")
                            st.progress(int(secondary["confidence"] * 100))
                            st.markdown(f"**Confidence:** {secondary['confidence']:.2%}")
                    
                try:
                    results = analyze_image_predictions(uploaded_file.getvalue())
                    display_results(results)
                    st.error(f"Error analyzing image: {response.text}")
                except Exception as e:
                    st.error(f"Print failed: {str(e)}")

        except Exception as e:
            from PIL import Image
            from io import BytesIO

            def analyze_image_predictions(file):
                contents = file
                image = Image.open(BytesIO(contents)).convert("RGB")

                result_c = predict_c(image)
                result_d = predict_d(image)

                if result_c["confidence"] > result_d["confidence"]:
                    result_pred = result_c
                    minor_result = result_d
                elif result_d["confidence"] > result_c["confidence"]:
                    result_pred = result_d
                    minor_result = result_c 
                else:
                    result_pred = result_c
                    minor_result = result_d

                result = {
                    "primary": result_pred,
                    "secondary": minor_result
                }
                return result
            
            def display_results(results):
                primary = results["primary"]
                secondary = results["secondary"]

                st.markdown("### Prediction Results")
                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("**Primary Classification**")
                    st.success(f"{primary['class']}")
                    st.progress(int(primary["confidence"] * 100))
                    st.caption(f"Confidence: {primary['confidence']:.1%}")

                with col2:
                    st.markdown("**Secondary Classification**")
                    st.info(f"{secondary['class']}")
                    st.progress(int(secondary["confidence"] * 100))
                    st.caption(f"Confidence: {secondary['confidence']:.1%}")
                
            try:
                results = analyze_image_predictions(uploaded_file.getvalue())
                display_results(results)
                st.error(f"Analysis failed: {str(e)}")
            except Exception as e:
                st.error(f"Error during processing: {str(e)}")

        except Exception as e:
            st.error(f"An error occurred during analysis: {str(e)}")
            import traceback
            st.error(traceback.format_exc())
else:
    if uploaded_file is None:
        st.info("Please upload an image or capture from camera to begin analysis")
    print("No file uploaded or capture not taken.")

# Sidebar Information
with st.sidebar:
        st.markdown("---")
        st.markdown("### SYSTEM CAPABILITIES")
        st.markdown("• Neural Network Classification")
        st.markdown("• Multi-Model Ensemble Analysis")
        st.markdown("• Evidence-Based Diagnostics")
        st.markdown("• Real-Time Image Processing")
        st.markdown("---")
        st.info("For Professional Medical Use Only")
        st.markdown("---")

# Footer - Simplified
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem 0;">
    <h3 style="color: #ffffff; font-weight: 700; font-size: 1.8rem; margin: 0; letter-spacing: 3px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">शुश्रुत</h3>
    <h4 style="color: #ffffff; font-weight: 600; font-size: 1.2rem; margin: 0.3rem 0;">SHUSHRUT AI</h4>
    <p style="color: #999999; font-size: 0.95rem; margin: 0.8rem 0;">Dermatology Diagnostic System</p>
    <p style="color: #666666; font-size: 0.85rem; margin: 0.3rem 0;">© 2025 Shushrut AI Technologies. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
st.caption("Advanced computer-aided diagnostic tool for licensed healthcare professionals.")
st.caption("Clinical decisions should be made by qualified medical personnel only.")
st.caption("FDA Disclaimer: Not intended for primary diagnostic use.")
st.caption("Deep Learning • PyTorch • CNN + DenseNet Architecture")