import os
import pandas as pd
from pypdf import PdfReader

base_path = "c:/Users/jibra/OneDrive/Desktop/internship"

def save_text(filename, content):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

def read_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        text = ""
        for i, page in enumerate(reader.pages):
            text += f"--- Page {i+1} ---\n"
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error: {e}"

# Assignment Details
assignment_text = read_pdf(os.path.join(base_path, "Assignement Details.pdf"))
save_text("assignment_text.txt", assignment_text)

# Data Input
data_input_text = read_pdf(os.path.join(base_path, "Data Input.pdf"))
save_text("data_input_text.txt", data_input_text)

# Excel
try:
    df = pd.read_excel(os.path.join(base_path, "Expected Output.xlsx"), header=None)
    excel_text = df.to_string()
    save_text("excel_dump.txt", excel_text)
except Exception as e:
    save_text("excel_dump.txt", f"Error: {e}")
