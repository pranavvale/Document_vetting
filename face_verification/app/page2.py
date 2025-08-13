import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from core.kyc.face_verifier_deep import FaceVerifierDeep
from PIL import Image

st.set_page_config(page_title="Face Match Verification", layout="wide")
st.title("🧑‍💼 Selfie-to-ID Face Match Verification")

# Upload section
selfie_file = st.file_uploader("Upload Selfie", type=["jpg", "jpeg", "png"])
doc_file = st.file_uploader("Upload KYC Document (with photo)", type=["jpg", "jpeg", "png"])

if selfie_file and doc_file:
    st.subheader("🔍 Matching Faces...")

    # Save uploaded files
    selfie_path = os.path.join("data/uploads", "uploaded_selfie.jpg")
    doc_path = os.path.join("data/uploads", "uploaded_doc.jpg")

    os.makedirs("data/uploads", exist_ok=True)
    with open(selfie_path, "wb") as f:
        f.write(selfie_file.getbuffer())
    with open(doc_path, "wb") as f:
        f.write(doc_file.getbuffer())

    # Display uploaded images
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**📸 Uploaded Selfie**")
        st.image(Image.open(selfie_path), width=250)

    with col2:
        st.markdown("**🆔 Uploaded Document**")
        st.image(Image.open(doc_path), width=250)

    # Run match
    verifier = FaceVerifierDeep()
    score, is_match = verifier.compare_faces(selfie_path, doc_path)

    # Show results
    st.subheader("✅ Match Result")
    st.markdown(f"**Match Score:** `{score}`")
    st.markdown(f"**Result:** {'✅ Face Match; KYC Verified' if is_match else '❌ No Match'}")

    if is_match:
        st.success("Face in document matches selfie ✅")
    else:
        st.error("Face in document does not match selfie ❌")

elif selfie_file or doc_file:
    st.info("Please upload both a selfie and a document image to proceed.")
 