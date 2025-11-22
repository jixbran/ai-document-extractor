# AI-Powered Document Structuring & Data Extraction

This project implements an AI-backed solution to transform unstructured PDF documents into structured Excel output. It was developed as part of an AI Intern assignment.

## Features
- **PDF Text Extraction**: Extracts raw text from PDF documents.
- **Intelligent Parsing**: Uses robust Regular Expressions (Regex) to identify key-value pairs and contextual comments.
- **Structured Output**: Generates an Excel file with `Key`, `Value`, and `Comments` columns, matching the required format.
- **Live Demo**: Includes a Streamlit web application for easy interaction.

## Project Structure
- `extractor.py`: Core logic for data extraction.
- `main.py`: Command-line script to process `Data Input.pdf`.
- `app.py`: Streamlit web application for the live demo.
- `requirements.txt`: Project dependencies.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Command Line
To process the default `Data Input.pdf` and generate `Output.xlsx`:
```bash
python main.py
```

### Live Demo (Streamlit)
To launch the web interface:
```bash
streamlit run app.py
```
Then open your browser at `http://localhost:8501`.

## Dependencies
- `pypdf`: For reading PDF files.
- `pandas`: For data manipulation and Excel export.
- `openpyxl`: Excel engine for pandas.
- `streamlit`: For the web interface.
