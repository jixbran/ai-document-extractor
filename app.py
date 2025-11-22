import streamlit as st
import pandas as pd
from io import BytesIO
from pypdf import PdfReader
from extractor import DataExtractor

def read_pdf(file):
    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None

st.set_page_config(page_title="AI Document Extractor", page_icon="📄")

st.title("📄 AI-Powered Document Structuring")
st.markdown("""
Upload a PDF document to extract structured data into an Excel file.
This tool uses regex-based parsing to identify key information and relationships.
""")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    if st.button("Extract Data"):
        with st.spinner("Extracting data..."):
            text = read_pdf(uploaded_file)
            
            if text:
                extractor = DataExtractor(text)
                data = extractor.extract_all()
                
                df = pd.DataFrame(data)
                
                # Reorder columns
                if not df.empty:
                    df = df[["Key", "Value", "Comments"]]
                    
                    st.success(f"Successfully extracted {len(df)} items!")
                    
                    # Show preview
                    st.subheader("Preview")
                    st.dataframe(df)
                    
                    # Convert to Excel
                    output = BytesIO()
                    with pd.ExcelWriter(output, engine='openpyxl') as writer:
                        df.to_excel(writer, index=True)
                    
                    st.download_button(
                        label="📥 Download Excel Output",
                        data=output.getvalue(),
                        file_name="Output.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                else:
                    st.warning("No data extracted. Please check the document format.")
