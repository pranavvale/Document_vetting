import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#import sys
#import os
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))


import streamlit as st
import os
import json
from core.vision.groq_vision_extractor import GroqVisionExtractor
from utils.postprocessor import KYCPostProcessor

st.set_page_config(page_title="KYC Field Extractor", layout="wide")

st.title("📄 KYC Document Field Extractor")

uploaded_files = st.file_uploader(
    "Upload scanned documents (JPG/PNG only):",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    st.subheader("🔍 Extracting fields using Groq Vision...")
    extractor = GroqVisionExtractor()
    extracted_data = {}

    for file in uploaded_files:
        file_name = file.name
        save_path = os.path.join("data/uploads", file_name)

        # Save file locally
        with open(save_path, "wb") as f:
            f.write(file.getbuffer())

        # Run extraction
        try:
            result = extractor.extract_fields(save_path)
            extracted_data[file_name] = result
        except Exception as e:
            st.error(f"❌ Error processing {file_name}: {e}")
            extracted_data[file_name] = {"error": str(e)}

    # Show extracted fields per document
    st.subheader("📂 Extracted Fields (Per Document)")
    for fname, fields in extracted_data.items():
        st.markdown(f"**🗂️ {fname}**")
        st.json(fields)

    # Post-processing to get unified result
    st.subheader("🧠 Unified KYC Profile")
    postprocessor = KYCPostProcessor()
    unified_output = postprocessor.unify_fields(extracted_data)
    st.json(unified_output)

    # Download unified result
    json_str = json.dumps(unified_output, indent=2)
    st.download_button("📥 Download Unified JSON", data=json_str, file_name="unified_kyc.json", mime="application/json")
 