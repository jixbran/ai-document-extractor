import os
import pandas as pd
from pypdf import PdfReader
from extractor import DataExtractor

def read_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None

def main():
    base_path = os.getcwd()
    input_pdf = os.path.join(base_path, "Data Input.pdf")
    output_excel = os.path.join(base_path, "Output.xlsx")

    print(f"Reading from: {input_pdf}")
    text = read_pdf(input_pdf)
    
    if not text:
        print("Failed to read PDF content.")
        return

    print("Extracting data...")
    extractor = DataExtractor(text)
    data = extractor.extract_all()

    print(f"Extracted {len(data)} items.")

    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Reorder columns to match expected output
    df = df[["Key", "Value", "Comments"]]

    # Save to Excel
    print(f"Saving to: {output_excel}")
    df.to_excel(output_excel, index=True)
    print("Done!")

if __name__ == "__main__":
    main()
