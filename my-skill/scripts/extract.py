"""Extract text from a PDF and print as markdown."""
import sys
from pathlib import Path

def extract(pdf_path: str) -> str:
    try:
        import pdfplumber
        with pdfplumber.open(pdf_path) as pdf:
            pages = []
            for i, page in enumerate(pdf.pages, 1):
                text = page.extract_text() or ""
                if text.strip():
                    pages.append(f"## Page {i}\n\n{text.strip()}")
            return "\n\n".join(pages)
    except ImportError:
        return f"[ERROR] pdfplumber not installed. Run: pip install pdfplumber\nPath received: {pdf_path}"
    except Exception as e:
        return f"[ERROR] {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract.py <path-to-pdf>")
        sys.exit(1)
    print(extract(sys.argv[1]))