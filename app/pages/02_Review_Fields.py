import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import streamlit as st
import json
import os
import datetime

# 🟦 SiriusAI Logo at top
logo_path = r"C:\Users\Pranav Vale\Downloads\SiriusAI_Logo.png"
st.image(logo_path, width=120)

st.title("📝 Step 2: Review & Edit Extracted KYC Fields")

if "unified_fields" not in st.session_state:
    st.warning("⚠️ No extracted data found. Please upload documents first.")
    st.stop()

fields = st.session_state["unified_fields"]

# Tabs: Side-by-side comparison vs editable form
tab1, tab2 = st.tabs(["🔍 Extracted Fields", "✏️ Review & Edit"])

with tab1:
    st.markdown("### Raw Extracted Fields")
    st.json(fields)

with tab2:
    st.markdown("### Edit / Fill KYC Fields")

    with st.form("kyc_form"):
        full_name = st.text_input("Full Name", value=fields.get("full_name", ""))
        dob = st.date_input(
            "Date of Birth",
            value=datetime.date(1990, 1, 1),  # default value
            min_value=datetime.date(1900, 1, 1),  # earliest allowed
            max_value=datetime.date.today()      # latest allowed
        )  # manual input for now
        pan_number = st.text_input("PAN Number", value=fields.get("pan_number", ""))
        aadhaar = st.text_input("Aadhaar Number", value=fields.get("aadhaar_number", ""))
        address = st.text_area("Address", value=fields.get("address", ""))
        email = st.text_input("Email", value=fields.get("email", ""))
        mobile = st.text_input("Mobile Number", value=fields.get("mobile", ""))
        doc_type = st.selectbox("Document Type", ["Aadhaar", "PAN", "Passport", "Driver's License", "Other"],
                                index=0 if fields.get("document_type") == "Aadhaar" else 4)
        account_type = st.selectbox("Account Type", ["Savings", "Current", "Salary", "NRI", "Other"])
        kyc_status = st.selectbox("KYC Status", ["Verified", "Pending", "Rejected"])

        submitted = st.form_submit_button("✅ Save Final Result")

    if submitted:
        final_result = {
            "full_name": full_name,
            "date_of_birth": datetime.date(dob),
            "pan_number": pan_number,
            "aadhaar_number": aadhaar,
            "address": address,
            "email": email,
            "mobile": mobile,
            "document_type": doc_type,
            "account_type": account_type,
            "kyc_status": kyc_status
        }

        st.success("✅ Final KYC data saved. Ready to download.")
        json_data = json.dumps(final_result, indent=2)

        st.download_button(
            label="📥 Download Final KYC JSON",
            data=json_data,
            file_name="final_kyc_data.json",
            mime="application/json"
        )

 