import os
import sys
import json
import traceback
import re
import pypdf

# Set project base path
PROJECT_BASE = "/Users/matthew/Digital Maths Tutoring/digital-dr-du"
sys.path.append(os.path.join(PROJECT_BASE, "extraction"))
sys.path.append(os.path.join(PROJECT_BASE, "extraction", "pipeline"))

from pipeline import PaperExtractor
from registry_tool import update_paper_status, REGISTRY_FILE

CONFIG_FILE = os.path.join(PROJECT_BASE, "extraction", "schedule_config.json")

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def load_registry():
    with open(REGISTRY_FILE, "r") as f:
        return json.load(f)

def mark_paper_scanned(course, year, school):
    try:
        with open(REGISTRY_FILE, "r") as f:
            registry = json.load(f)
        registry[course][year][school]["scanned"] = True
        with open(REGISTRY_FILE, "w") as f:
            json.dump(registry, f, indent=2)
        print(f"[SPP Info]: Flagged {school} ({course.upper()}, {year}) as scanned in registry.")
    except Exception as e:
        print(f"Warning: Failed to mark paper as scanned in registry: {e}")

def run_scheduled_extraction():
    print("==================================================")
    print("      SCHEDULED TRIAL PAPER EXTRACTION WORKFLOW")
    print("==================================================")
    
    # 1. Load active configuration
    config = load_config()
    ext1_limit = config.get("ext1_papers_to_extract", 0)
    ext2_limit = config.get("ext2_papers_to_extract", 0)
    
    print(f"Configuration loaded:")
    print(f"  - Extension 1 Papers to Extract: {ext1_limit}")
    print(f"  - Extension 2 Papers to Extract: {ext2_limit}")
    
    # 2. Select Oldest Pending Papers
    registry = load_registry()
    selected_papers = []
    
    for course, limit in [("ext1", ext1_limit), ("ext2", ext2_limit)]:
        if limit <= 0:
            continue
            
        pending_list = []
        for year in sorted(registry[course].keys()):
            for school in sorted(registry[course][year].keys()):
                paper_data = registry[course][year][school]
                if paper_data.get("status") == "pending":
                    pending_list.append({
                        "course": course,
                        "year": year,
                        "school": school,
                        "pdf_path": paper_data.get("pdf_path")
                    })
        
        # Select the top N oldest/alphabetical papers
        # Sort key: year first (already sorted because sorted(keys())), then school alphabetically
        pending_list.sort(key=lambda x: (x["year"], x["school"].lower()))
        selected_for_course = pending_list[:limit]
        selected_papers.extend(selected_for_course)
        
    if not selected_papers:
        print("\nNo pending papers selected for extraction. Workflow finished.")
        return []
        
    print(f"\nSelected {len(selected_papers)} papers for extraction:")
    for paper in selected_papers:
        print(f"  - {paper['course'].upper()} | {paper['year']} | {paper['school']}")
        
    # 3. Execute Extraction
    run_results = []
    
    for paper in selected_papers:
        course = paper["course"]
        year = paper["year"]
        school = paper["school"]
        pdf_path = paper["pdf_path"]
        
        print(f"\n>>> Processing paper: {school} ({course.upper()}, {year})")
        print(f"    PDF Path: {pdf_path}")
        
        # Immediately set status to processing
        update_paper_status(course, year, school, "processing")
        
        try:
            reader = pypdf.PdfReader(pdf_path)
            num_pages = len(reader.pages)
            
            # Scanned Paper Protocol (SPP) detection
            # Combine text of pages 1 to min(5, num_pages)
            sample_text = ""
            for idx in range(min(5, num_pages)):
                sample_text += reader.pages[idx].extract_text() or ""
                
            is_scanned = len(sample_text.strip()) < 50
            
            if is_scanned:
                print(f"[SPP Warning]: Scanned paper detected for {school} ({course.upper()}, {year}).")
                mark_paper_scanned(course, year, school)
                # Fall back to standard split
                s_start = num_pages // 2 + 1
                print(f"[SPP Info]: Falling back to default split -> Solutions start page: {s_start}")
            else:
                # Smart split heuristic: find where solution text starts
                s_start = 14
                if num_pages < 24:
                    s_start = num_pages // 2 + 1
                    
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
            
            # Run extraction
            extractor = PaperExtractor(
                pdf_path,
                year,
                school,
                q_range=(1, s_start - 1),
                s_range=(s_start, num_pages),
                course=course
            )
            
            success = extractor.run()
            
            if success:
                run_results.append({
                    "course": course,
                    "year": year,
                    "school": school,
                    "status": "raw_extracted",
                    "scanned": is_scanned,
                    "pages": num_pages
                })
            else:
                raise Exception("PaperExtractor run returned False")
                
        except Exception as e:
            tb_str = traceback.format_exc()
            print(f"ERROR: Extraction failed for {school} ({course.upper()}, {year}): {e}")
            print(tb_str)
            
            # Update status in registry.json to failed
            update_paper_status(course, year, school, "failed", feedback={"traceback": tb_str})
            
            run_results.append({
                "course": course,
                "year": year,
                "school": school,
                "status": "failed",
                "scanned": False,
                "pages": 0,
                "error": str(e)
            })
            
    return run_results

if __name__ == "__main__":
    results = run_scheduled_extraction()
    print("\nExtraction run complete. Results:")
    print(json.dumps(results, indent=2))
