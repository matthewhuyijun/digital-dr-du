import os
import json
import re
import glob

PROJECT_BASE = "/Users/matthew/Digital Maths Tutoring/digital-dr-du"
TRIAL_EX1_BASE = "/Users/matthew/Desktop/shared/trial paper/trial(ex1)"
TRIAL_EX2_BASE = "/Users/matthew/Desktop/shared/trial paper/trial(ex2)"
REGISTRY_FILE = os.path.join(PROJECT_BASE, "extraction", "registry.json")

def clean_school_name(filename):
    # Removes patterns like " 2024 3U Trials & Solutions.pdf" or " 2023 4U Trials & Solutions.pdf"
    name = re.sub(r'\s+\d{4}\s+(3U|4U)\s+Trials?\s+&\s+Solutions?\.pdf', '', filename, flags=re.IGNORECASE)
    # Generic replacement just in case
    name = re.sub(r'\s+\d{4}\s+.*\.pdf$', '', name, flags=re.IGNORECASE)
    return name.strip().replace(" ", "_")

def scan_and_initialize():
    print("Scanning directories to initialize registry...")
    
    # Load existing registry if it exists to preserve feedback/approved status
    existing_registry = {}
    if os.path.exists(REGISTRY_FILE):
        try:
            with open(REGISTRY_FILE, "r") as f:
                existing_registry = json.load(f)
        except Exception as e:
            print(f"Warning: Failed to load existing registry: {e}")

    registry = {
        "ext1": {},
        "ext2": {}
    }
    
    # 1. Scan Extension 1 (3U) Papers (years 2020-2025)
    for year in ["2020", "2021", "2022", "2023", "2024", "2025"]:
        registry["ext1"][year] = {}
        dir_path = os.path.join(TRIAL_EX1_BASE, year)
        if os.path.exists(dir_path):
            pdf_paths = glob.glob(os.path.join(dir_path, "*.pdf"))
            for path in pdf_paths:
                filename = os.path.basename(path)
                school = clean_school_name(filename)
                
                # Check for existing data
                existing_data = existing_registry.get("ext1", {}).get(year, {}).get(school, {})
                
                # Determine current status based on folders in question_bank
                status = detect_status("ext1", year, school)
                
                # Preserving manually set statuses/feedbacks if they were already advanced
                if existing_data:
                    # Keep approved status and feedback if already present
                    if existing_data.get("status") in ["approved", "transcribed"] and status != "transcribed":
                        status = existing_data.get("status")
                    feedback = existing_data.get("feedback", {})
                else:
                    feedback = {}
                
                registry["ext1"][year][school] = {
                    "pdf_path": path,
                    "status": status,
                    "feedback": feedback
                }

    # 2. Scan Extension 2 (4U) Papers (years 2020-2025)
    for year in ["2020", "2021", "2022", "2023", "2024", "2025"]:
        registry["ext2"][year] = {}
        dir_name = f"{year} trial(ex2)"
        dir_path = os.path.join(TRIAL_EX2_BASE, dir_name)
        if os.path.exists(dir_path):
            pdf_paths = glob.glob(os.path.join(dir_path, "*.pdf"))
            for path in pdf_paths:
                filename = os.path.basename(path)
                school = clean_school_name(filename)
                
                # Check for existing data
                existing_data = existing_registry.get("ext2", {}).get(year, {}).get(school, {})
                
                # Determine current status based on folders in question_bank
                status = detect_status("ext2", year, school)
                
                # Preserving manually set statuses/feedbacks if they were already advanced
                if existing_data:
                    if existing_data.get("status") in ["approved", "transcribed"] and status != "transcribed":
                        status = existing_data.get("status")
                    feedback = existing_data.get("feedback", {})
                else:
                    feedback = {}
                
                registry["ext2"][year][school] = {
                    "pdf_path": path,
                    "status": status,
                    "feedback": feedback
                }

    # Save registry
    os.makedirs(os.path.dirname(REGISTRY_FILE), exist_ok=True)
    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f, indent=2)
    print(f"Registry successfully initialized at {REGISTRY_FILE}")
    print_summary(registry)

def detect_status(course, year, school):
    suffix = "_3U" if course == "ext1" else "_4U"
    
    # 1. Canonical 4-level hierarchy check
    canonical_school_path = os.path.join(PROJECT_BASE, "extraction", "question_bank", course, year, school + suffix)
    if os.path.exists(canonical_school_path):
        q_folders = [d for d in os.listdir(canonical_school_path) if os.path.isdir(os.path.join(canonical_school_path, d)) and d.startswith("Q")]
        if q_folders:
            has_md = False
            for qf in q_folders:
                q_dir = os.path.join(canonical_school_path, qf)
                if os.path.exists(os.path.join(q_dir, "question.md")):
                    has_md = True
                    break
                try:
                    subdirs = [d for d in os.listdir(q_dir) if os.path.isdir(os.path.join(q_dir, d))]
                    for sd in subdirs:
                        if os.path.exists(os.path.join(q_dir, sd, "question.md")):
                            has_md = True
                            break
                except Exception:
                    pass
                if has_md:
                    break
            if has_md:
                return "transcribed"
        return "raw_extracted"
        
    # 2. Legacy High-Fidelity transcribed folder check
    hi_fi_folder_name = f"{school}_{year}_Ext1_Trial" if course == "ext1" else f"{school}_{year}_Ext2_Trial"
    hi_fi_path = os.path.join(PROJECT_BASE, "extraction", "question_bank", hi_fi_folder_name)
    if os.path.exists(hi_fi_path):
        return "transcribed"
        
    # 3. Legacy Raw Extracted folder check
    raw_path = os.path.join(PROJECT_BASE, "extraction", "question_bank", year, school + suffix)
    if os.path.exists(raw_path):
        return "raw_extracted"
        
    # 4. Legacy check without suffix (e.g. Ascham or Baulkham_Hills directly under 2024)
    legacy_path = os.path.join(PROJECT_BASE, "extraction", "question_bank", year, school)
    if os.path.exists(legacy_path):
        return "raw_extracted"
        
    return "pending"

def update_paper_status(course, year, school, status, feedback=None):
    if not os.path.exists(REGISTRY_FILE):
        print("Registry not initialized. Scanning first...")
        scan_and_initialize()
        
    with open(REGISTRY_FILE, "r") as f:
        registry = json.load(f)
        
    if course not in registry or year not in registry[course] or school not in registry[course][year]:
        print(f"Error: Paper {school} ({course.upper()}) in {year} not found in registry.")
        return False
        
    paper = registry[course][year][school]
    paper["status"] = status
    if feedback is not None:
        paper["feedback"] = feedback
        
    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f, indent=2)
    print(f"Updated status of {school} ({course.upper()}, {year}) -> {status}")
    return True

def print_summary(registry=None):
    if registry is None:
        if not os.path.exists(REGISTRY_FILE):
            print("Registry not found.")
            return
        with open(REGISTRY_FILE, "r") as f:
            registry = json.load(f)
            
    summary = {
        "ext1": {"pending": 0, "raw_extracted": 0, "transcribed": 0, "approved": 0},
        "ext2": {"pending": 0, "raw_extracted": 0, "transcribed": 0, "approved": 0}
    }
    
    for course in ["ext1", "ext2"]:
        for year in registry[course]:
            for school in registry[course][year]:
                status = registry[course][year][school].get("status", "pending")
                if status in summary[course]:
                    summary[course][status] += 1
                    
    print("\n" + "="*40)
    print("      TRIAL PAPERS EXTRACTION SUMMARY")
    print("="*40)
    print("EXTENSION 1 (3U) PAPERS:")
    print(f"  🔴 Pending:       {summary['ext1']['pending']}")
    print(f"  🟡 Raw Extracted: {summary['ext1']['raw_extracted']}")
    print(f"  🔵 Transcribed:   {summary['ext1']['transcribed']}")
    print(f"  🟢 Approved:      {summary['ext1']['approved']}")
    print("-"*40)
    print("EXTENSION 2 (4U) PAPERS:")
    print(f"  🔴 Pending:       {summary['ext2']['pending']}")
    print(f"  🟡 Raw Extracted: {summary['ext2']['raw_extracted']}")
    print(f"  🔵 Transcribed:   {summary['ext2']['transcribed']}")
    print(f"  🟢 Approved:      {summary['ext2']['approved']}")
    print("="*40 + "\n")

def list_review_items():
    if not os.path.exists(REGISTRY_FILE):
        return "No registry found. Run scan first."
        
    with open(REGISTRY_FILE, "r") as f:
        registry = json.load(f)
        
    review_list = []
    
    for course in ["ext1", "ext2"]:
        for year in registry[course]:
            for school in registry[course][year]:
                paper = registry[course][year][school]
                if paper.get("status") == "transcribed":
                    # Locate high-fidelity folder
                    suffix = "_3U" if course == "ext1" else "_4U"
                    school_dir = os.path.join(PROJECT_BASE, "extraction", "question_bank", course, year, school + suffix)
                    if not os.path.exists(school_dir):
                        hi_fi_folder = f"{school}_{year}_Ext1_Trial" if course == "ext1" else f"{school}_{year}_Ext2_Trial"
                        school_dir = os.path.join(PROJECT_BASE, "extraction", "question_bank", hi_fi_folder)
                    
                    if not os.path.exists(school_dir):
                        continue
                        
                    # Scan Qxx folders
                    q_folders = sorted([d for d in os.listdir(school_dir) if os.path.isdir(os.path.join(school_dir, d)) and re.match(r'^Q\d{2}$', d)])
                    
                    for q in q_folders:
                        q_dir = os.path.join(school_dir, q)
                        
                        # Find original png crops
                        png_crops = sorted([f for f in os.listdir(q_dir) if f.endswith(".png") and not "solution" in f.lower() and not "generated" in f.lower()])
                        
                        # Find generated SVGs
                        generated_svgs = sorted([f for f in os.listdir(q_dir) if f.endswith(".svg")])
                        
                        # If a diagram needs review
                        if png_crops or generated_svgs:
                            feedback = paper.get("feedback", {}).get(q, "")
                            review_list.append({
                                "school": school,
                                "year": year,
                                "course": course.upper(),
                                "question": q,
                                "dir_path": q_dir,
                                "crops": [os.path.join(q_dir, p) for p in png_crops],
                                "svgs": [os.path.join(q_dir, s) for s in generated_svgs],
                                "feedback": feedback
                            })
                            
    return review_list

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "summary":
        print_summary()
    elif len(sys.argv) > 1 and sys.argv[1] == "review":
        items = list_review_items()
        print(json.dumps(items, indent=2))
    else:
        scan_and_initialize()
