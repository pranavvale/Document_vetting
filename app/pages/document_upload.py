import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import streamlit as st
import os
import json
from core.vision.groq_vision_extractor import GroqVisionExtractor
from utils.postprocessor import KYCPostProcessor

st.title("📄 Step 1: Upload KYC Documents")

uploaded_files = st.file_uploader(
    "Upload scanned documents (JPG/PNG only):",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    extractor = GroqVisionExtractor()
    extracted_data = {}

    st.subheader("🔍 Extracting fields...")

    for file in uploaded_files:
        file_name = file.name
        save_path = os.path.join("data/uploads", file_name)
        os.makedirs("data/uploads", exist_ok=True)

        with open(save_path, "wb") as f:
            f.write(file.getbuffer())

        try:
            result = extractor.extract_fields(save_path)
            extracted_data[file_name] = result
        except Exception as e:
            st.error(f"Error processing {file_name}: {e}")
            extracted_data[file_name] = {"error": str(e)}

    postprocessor = KYCPostProcessor()
    unified_output = postprocessor.unify_fields(extracted_data)

    st.success("✅ Extraction complete. Click below to proceed.")

    # Store in session state
    st.session_state["unified_fields"] = unified_output

    if st.button("➡️ Go to Review & Edit Fields"):
        st.switch_page("pages/02_Review_Fields.py")
 