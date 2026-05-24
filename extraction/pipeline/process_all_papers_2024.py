import os
import re
import sys
import glob
import pypdf

# Add parent directory to path to import PaperExtractor
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from pipeline import PaperExtractor

PROJECT_BASE = "/Users/matthew/Digital Maths Tutoring/digital-dr-du"
TRIAL_EX1_BASE = "/Users/matthew/Desktop/shared/trial paper/trial(ex1)"
TRIAL_EX2_BASE = "/Users/matthew/Desktop/shared/trial paper/trial(ex2)"
PROGRESS_FILE = os.path.join(PROJECT_BASE, "extraction_progress.md")

def get_2024_papers():
    papers = []
    
    # 1. Ext 1 (3U) papers
    dir_ex1_2024 = os.path.join(TRIAL_EX1_BASE, "2024")
    if os.path.exists(dir_ex1_2024):
        pdf_paths = glob.glob(os.path.join(dir_ex1_2024, "*.pdf"))
        for path in sorted(pdf_paths):
            papers.append({
                'path': path,
                'course': 'ext1',
                'year': '2024'
            })
            
    # 2. Ext 2 (4U) papers
    dir_ex2_2024 = os.path.join(TRIAL_EX2_BASE, "2024 trial(ex2)")
    if os.path.exists(dir_ex2_2024):
        pdf_paths = glob.glob(os.path.join(dir_ex2_2024, "*.pdf"))
        for path in sorted(pdf_paths):
            papers.append({
                'path': path,
                'course': 'ext2',
                'year': '2024'
            })
            
    return papers

def update_dashboard_with_all_papers(papers_info):
    print("\n" + "="*40)
    print("      EXTRACTION RUN SUMMARY")
    print("="*40)
    success_count = sum(1 for p in papers_info if p['status'] == 'success')
    failed_count = sum(1 for p in papers_info if p['status'] == 'failed')
    print(f"Successfully processed: {success_count} papers")
    print(f"Failed to process:     {failed_count} papers")
    print("="*40 + "\n")

def main():
    print("Starting 24/7 background bulk trial extraction...")
    papers = get_2024_papers()
    print(f"Found {len(papers)} papers to process in 2024 trial directories.")
    
    papers_info = []
    
    for paper in papers:
        pdf_path = paper['path']
        course = paper['course']
        year = paper['year']
        
        file_name = os.path.basename(pdf_path)
        
        # Clean school name using regex
        school_name = file_name
        school_name = re.sub(r'\s+\d{4}\s+(3U|4U)\s+Trials?\s+&\s+Solutions?\.pdf', '', school_name, flags=re.IGNORECASE)
        school_name = school_name.replace(" ", "_")
        
        print(f"\nProcessing: {school_name} ({course.upper()})...")
        try:
            reader = pypdf.PdfReader(pdf_path)
            num_pages = len(reader.pages)
            
            # Smart split heuristic: find where solution text or scanned pages start
            s_start = 14
            if num_pages < 24:
                s_start = num_pages // 2 + 1
            
            found = False
            keywords = [
                "suggested solutions", "suggested solution",
                "marking guidelines", "marking guideline",
                "sample answers", "sample answer",
                "multiple choice answers", "multiple choice answer",
                "marking criteria", "marker's comments",
                "suggested answers", "suggested answer",
                "solutions to", "answers to"
            ]
            
            for idx in range(max(4, num_pages // 3), num_pages):
                p_text = reader.pages[idx].extract_text() or ""
                p_text_lower = p_text.lower()
                if any(kw in p_text_lower for kw in keywords):
                    s_start = idx + 1
                    found = True
                    break
                for line in p_text_lower.split("\n"):
                    line = line.strip()
                    if line.startswith("solutions") or line.startswith("answers") or line.startswith("suggested solutions"):
                        s_start = idx + 1
                        found = True
                        break
                if found:
                    break
                    
            print(f"Smart Split Heuristic -> Questions: Pages 1-{s_start-1}, Solutions: Pages {s_start}-{num_pages}")
            
            extractor = PaperExtractor(
                pdf_path, 
                year, 
                school_name,
                q_range=(1, s_start - 1),
                s_range=(s_start, num_pages),
                course=course
            )
            success = extractor.run()
            
            if success:
                # Count diagrams extracted inside the output folder (which now has _3U or _4U appended)
                suffix = "_3U" if course == "ext1" else "_4U"
                school_dir = os.path.join(PROJECT_BASE, "extraction", "question_bank", year, school_name + suffix)
                diag_count = len([f for f in os.listdir(school_dir) if f.startswith("page_") and f.endswith(".png")]) if os.path.exists(school_dir) else 0
                
                papers_info.append({
                    'school': school_name,
                    'year': year,
                    'course': course,
                    'status': 'success',
                    'num_diags': diag_count
                })
            else:
                papers_info.append({
                    'school': school_name,
                    'year': year,
                    'course': course,
                    'status': 'failed'
                })
                
        except Exception as e:
            print(f"Error processing {school_name}: {e}")
            papers_info.append({
                'school': school_name,
                'year': year,
                'course': course,
                'status': 'failed'
            })
            
    # Update progress dashboard
    update_dashboard_with_all_papers(papers_info)

if __name__ == "__main__":
    main()
