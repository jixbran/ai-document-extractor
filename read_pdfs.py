import os
from pypdf import PdfReader

def read_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error reading {file_path}: {e}"

if __name__ == "__main__":
    base_path = "c:/Users/jibra/OneDrive/Desktop/internship"
    assignment_path = os.path.join(base_path, "Assignement Details.pdf")
    data_input_path = os.path.join(base_path, "Data Input.pdf")
    
    print("--- Assignment Details ---")
    print(read_pdf(assignment_path))
    print("\n--- Data Input ---")
    print(read_pdf(data_input_path))
