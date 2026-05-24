import os
import pdfplumber

def main():
    pdf_path = "/Users/matthew/Desktop/shared/trial paper/trial(ex2)/2024 trial(ex2)/Sydney Boys 2024 4U Trials & Solutions.pdf"
    output_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/scratch/extracted_text"
    os.makedirs(output_dir, exist_ok=True)
    
    with pdfplumber.open(pdf_path) as pdf:
        for idx, page in enumerate(pdf.pages):
            page_num = idx + 1
            text = page.extract_text() or ""
            txt_path = os.path.join(output_dir, f"page_{page_num:02d}.txt")
            with open(txt_path, "w") as f:
                f.write(text)
            print(f"Saved page {page_num:02d} -> {txt_path}")

if __name__ == "__main__":
    main()
