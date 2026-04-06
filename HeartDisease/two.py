from pypdf import PdfReader
import spacy
import os

PDF_PATH = "heart_disease_medical_report_sample.pdf"
NLP_MODEL = "en_core_web_sm"

def extract_text_from_pdf(pdf_path):
    """Extracts all text content from a PDF file."""
    text = ""
    try:
        if not os.path.exists(pdf_path):
            return f"Error: PDF not found at {pdf_path}"
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error reading PDF: {e}"

def initialize_nlp_pipeline(text):
    """Initializes spaCy model and processes the extracted text."""
    try:
        nlp = spacy.load(NLP_MODEL)
    except OSError:
        print(f"Error loading {NLP_MODEL}. Run: python -m spacy download {NLP_MODEL}")
        return None

    if text and "Error" not in text:
        doc = nlp(text)
        print("Text successfully tokenized and processed with spaCy.")
        
        entities = [(ent.text, ent.label_) for ent in doc.ents]
        print(f"Found {len(entities)} generic entities. NER process starts here.")
        return doc
    return None

extracted_text = extract_text_from_pdf(PDF_PATH)
if "Error" not in extracted_text:
    print(f"Extracted snippet: {extracted_text[:200]}...")
    doc = initialize_nlp_pipeline(extracted_text)
else:
    print(extracted_text)
