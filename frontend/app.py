import streamlit as st
import requests
import pandas as pd
import io

st.title("🧾 AI Invoice OCR System")

uploaded_file = st.file_uploader(
    "Upload Invoice Image", 
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:
    st.image(
        uploaded_file, 
        caption="Uploaded Image", 
        use_container_width=True
    )

    if st.button("Extract Data"):
        with st.spinner("Processing invoice..."):
            try:
                # Prepare the file for the POST request
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type
                    )
                }
                
                response = requests.post(
                    "http://127.0.0.1:5000/ocr",
                    files=files
                )

                if response.status_code == 200:
                    data = response.json()

                    # 📄 JSON View
                    st.subheader("📄 Extracted JSON")
                    st.json(data["structured_data"])

                    # 📊 Table View
                    st.subheader("📊 Table View")
                    # data["structured_data"] is a dict, wrap in a list to make it a row
                    df = pd.DataFrame([data["structured_data"]])
                    st.dataframe(df)

                    # 📥 Excel Download (in-memory)
                    st.subheader("📥 Download Excel")

                    output = io.BytesIO()
                    # Ensure you have 'openpyxl' installed: pip install openpyxl
                    with pd.ExcelWriter(output, engine="openpyxl") as writer:
                        df.to_excel(writer, index=False)
                    
                    output.seek(0)

                    st.download_button(
                        label="Download Excel",
                        data=output,
                        file_name="invoice_data.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

                else:
                    st.error(f"Error processing file: Server returned {response.status_code}")
            
            except requests.exceptions.ConnectionError:
                st.error("Connection failed. Make sure your Flask backend is running at http://127.0.0.1:5000")