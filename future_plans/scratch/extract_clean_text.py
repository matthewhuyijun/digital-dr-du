import pdfplumber

def main():
    pdf_path = "/Users/matthew/Desktop/shared/trial paper/trial(ex2)/2024 trial(ex2)/Sydney Boys 2024 4U Trials & Solutions.pdf"
    
    with pdfplumber.open(pdf_path) as pdf:
        # Questions pages: 6 to 14 (1-indexed, so indices 5 to 13)
        print("=== QUESTIONS TEXT ===")
        for idx in range(5, 14):
            page = pdf.pages[idx]
            text = page.extract_text()
            print(f"\n--- PAGE {idx+1} ---")
            print(text)
            
        # Solutions pages for Q11 and Q12: 21 to 32 (1-indexed, so indices 20 to 31)
        print("\n\n=== SOLUTIONS TEXT (Q11-Q12) ===")
        for idx in range(20, 32):
            page = pdf.pages[idx]
            text = page.extract_text()
            print(f"\n--- PAGE {idx+1} ---")
            print(text)

if __name__ == "__main__":
    main()
