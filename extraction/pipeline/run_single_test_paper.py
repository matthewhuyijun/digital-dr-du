import os
import sys
import re
import pypdf

# Add parent directory to path to import PaperExtractor
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from pipeline import PaperExtractor

TRIAL_EX1_BASE = "/Users/matthew/Desktop/shared/trial paper/trial(ex1)"
TRIAL_EX2_BASE = "/Users/matthew/Desktop/shared/trial paper/trial(ex2)"

def test_single_paper(school_name_query="James Ruse"):
    dir_2024_ex1 = os.path.join(TRIAL_EX1_BASE, "2024")
    dir_2024_ex2 = os.path.join(TRIAL_EX2_BASE, "2024 trial(ex2)")
    
    pdf_path = None
    course = None
    school_name = None
    
    # 1. Search Ext 2 first
    if os.path.exists(dir_2024_ex2):
        pdf_files = [f for f in os.listdir(dir_2024_ex2) if school_name_query.lower() in f.lower() and f.endswith(".pdf")]
        if pdf_files:
            pdf_path = os.path.join(dir_2024_ex2, pdf_files[0])
            course = "ext2"
            school_name = pdf_files[0]
            school_name = re.sub(r'\s+\d{4}\s+(3U|4U)\s+Trials?\s+&\s+Solutions?\.pdf', '', school_name, flags=re.IGNORECASE)
            school_name = school_name.replace(" ", "_")
            
    # 2. Search Ext 1 if not found
    if not pdf_path and os.path.exists(dir_2024_ex1):
        pdf_files = [f for f in os.listdir(dir_2024_ex1) if school_name_query.lower() in f.lower() and f.endswith(".pdf")]
        if pdf_files:
            pdf_path = os.path.join(dir_2024_ex1, pdf_files[0])
            course = "ext1"
            school_name = pdf_files[0]
            school_name = re.sub(r'\s+\d{4}\s+(3U|4U)\s+Trials?\s+&\s+Solutions?\.pdf', '', school_name, flags=re.IGNORECASE)
            school_name = school_name.replace(" ", "_")
            
    if not pdf_path:
        print(f"Error: No PDF matches '{school_name_query}' in 2024 trial directories.")
        return
        
    print(f"Found matching PDF: {pdf_path}")
    print(f"Course: {course.upper()}")
    print(f"Target School Name: {school_name}")
    
    try:
        reader = pypdf.PdfReader(pdf_path)
        num_pages = len(reader.pages)
        print(f"Total PDF pages: {num_pages}")
        
        # Smart split heuristic: find where solution text starts
        s_start = 14
        if num_pages < 24:
            s_start = num_pages // 2 + 1
            
        # Ignore early occurrences of keywords in the first few pages
        start_search_idx = max(4, num_pages // 3)
        keywords = [
            "suggested solutions", "suggested solution",
            "marking guidelines", "marking guideline",
            "sample answers", "sample answer",
            "multiple choice answers", "multiple choice answer",
            "marking criteria", "marker's comments",
            "suggested answers", "suggested answer",
            "solutions to", "answers to"
        ]
        
        found = False
        for idx in range(start_search_idx, num_pages):
            text = reader.pages[idx].extract_text() or ""
            text_lower = text.lower()
            if any(kw in text_lower for kw in keywords):
                s_start = idx + 1
                found = True
                break
            for line in text_lower.split("\n"):
                line = line.strip()
                if line.startswith("solutions") or line.startswith("answers") or line.startswith("suggested solutions"):
                    s_start = idx + 1
                    found = True
                    break
            if found:
                break
                
        print(f"Smart Split Heuristic -> Questions: Pages 1-{s_start-1}, Solutions: Pages {s_start}-{num_pages}")
        
        # Set status to processing in registry.json before starting
        try:
            parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            if parent_dir not in sys.path:
                sys.path.append(parent_dir)
            from registry_tool import update_paper_status
            update_paper_status(course, "2024", school_name, "processing")
        except Exception as e:
            print(f"Warning: Failed to update status to processing: {e}")
            
        extractor = PaperExtractor(
            pdf_path, 
            2024, 
            school_name,
            q_range=(1, s_start - 1),
            s_range=(s_start, num_pages),
            course=course
        )
        
        success = extractor.run()
        if success:
            suffix = "_3U" if course == "ext1" else "_4U"
            print("\n==================================================")
            print(f"SUCCESS: Finished extracting {school_name}!")
            print(f"Check results in: /Users/matthew/Digital Maths Tutoring/digital-dr-du/extraction/question_bank/2024/{school_name}{suffix}/")
            print("==================================================")
        else:
            print(f"FAILED to extract {school_name}.")
            
    except Exception as e:
        print(f"Error processing paper: {e}")

if __name__ == "__main__":
    # By default, run James Ruse as the test paper!
    target = "James Ruse"
    if len(sys.argv) > 1:
        target = sys.argv[1]
    test_single_paper(target)
