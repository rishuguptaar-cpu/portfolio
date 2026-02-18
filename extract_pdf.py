import pypdf
import sys

try:
    reader = pypdf.PdfReader("Document.pdf")
    text = ""
    for page in reader.pages:
        try:
            # Try layout mode if available (newer pypdf)
            text += page.extract_text(extraction_mode="layout") + "\n"
        except TypeError:
            # Fallback to default
            text += page.extract_text() + "\n"
    print(text)
except Exception as e:
    print(f"Error: {e}")
