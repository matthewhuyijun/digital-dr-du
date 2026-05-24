import os
import sys
import pypdf

# Add the extraction folder to python path to import PaperExtractor
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from pipeline import PaperExtractor

def main():
    pdf_path = "/Users/matthew/Desktop/shared/trial paper/trial(ex2)/2024 trial(ex2)/Sydney Boys 2024 4U Trials & Solutions.pdf"
    
    if not os.path.exists(pdf_path):
        print(f"Error: Target PDF not found at {pdf_path}")
        return
        
    print(f"Found target PDF: {pdf_path}")
    
    # We pass exam_year='' to make it output directly into question_bank/Sydney_Boys_2024_Ext2_Trial
    extractor = PaperExtractor(
        pdf_path=pdf_path,
        exam_year="",
        school_name="Sydney_Boys_2024_Ext2_Trial",
        q_range=(1, 14),
        s_range=(15, 65)
    )
    
    success = extractor.run()
    if success:
        print("\n==================================================")
        print("SUCCESS: Finished extracting Sydney Boys!")
        print("Check results in: /Users/matthew/Digital Maths Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/")
        print("==================================================")
    else:
        print("FAILED to extract Sydney Boys.")

if __name__ == "__main__":
    main()
