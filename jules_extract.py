#!/usr/bin/env python3
"""
Jules-compatible paper extraction runner.
Usage: python3 jules_extract.py <pdf_path> <course> <year> <school_name>
Example: python3 jules_extract.py test_papers/ext1/2020/Manly\ 2020\ 3U\ Trials\ \&\ Solutions.pdf ext1 2020 Manly
"""
import os, sys, re, subprocess

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))

def install_deps():
    subprocess.run(["apt-get", "update", "-qq"], check=True)
    subprocess.run(["apt-get", "install", "-y", "-qq", "poppler-utils"], check=True)
    subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                    "pypdf", "pdfplumber", "pillow", "pdf2image", "pyyaml"], check=True)

def smart_split(pdf_path):
    from pypdf import PdfReader
    reader = PdfReader(pdf_path)
    num_pages = len(reader.pages)
    s_start = 14
    if num_pages < 24:
        s_start = num_pages // 2 + 1
    start_search_idx = max(4, num_pages // 3)
    keywords = ["suggested solutions", "suggested solution", "marking guidelines",
                "sample answers", "sample answer", "multiple choice answers",
                "marking criteria", "marker's comments", "suggested answers",
                "suggested answer", "solutions to", "answers to"]
    for idx in range(start_search_idx, num_pages):
        text = (reader.pages[idx].extract_text() or "").lower()
        if any(kw in text for kw in keywords):
            s_start = idx + 1
            break
        for line in text.split("\n"):
            line = line.strip()
            if line.startswith("solutions") or line.startswith("answers") or line.startswith("suggested solutions"):
                s_start = idx + 1
                break
        else:
            continue
        break
    return num_pages, s_start

def main():
    if len(sys.argv) < 5:
        print("Usage: jules_extract.py <pdf_path> <course> <year> <school_name>")
        sys.exit(1)
    pdf_rel = sys.argv[1]
    course = sys.argv[2]
    year = sys.argv[3]
    school = sys.argv[4]
    pdf_abs = os.path.join(REPO_ROOT, pdf_rel)
    if not os.path.exists(pdf_abs):
        print(f"ERROR: PDF not found at {pdf_abs}")
        sys.exit(1)
    os.chdir(REPO_ROOT)
    sys.path.insert(0, os.path.join(REPO_ROOT, "extraction", "pipeline"))
    sys.path.insert(0, os.path.join(REPO_ROOT, "extraction"))

    print("=== Jules Paper Extraction ===")
    print(f"PDF: {pdf_rel}")
    print(f"Course: {course}, Year: {year}, School: {school}\n")

    print("--- Installing dependencies ---")
    install_deps()
    print("Dependencies ready.\n")

    num_pages, s_start = smart_split(pdf_abs)
    q_end = s_start - 1
    print(f"PDF has {num_pages} pages. Questions: 1-{q_end}, Solutions: {s_start}-{num_pages}\n")

    from pipeline import PaperExtractor
    from registry_tool import update_paper_status

    update_paper_status(course, year, school, "processing")
    extractor = PaperExtractor(pdf_abs, int(year), school,
                               q_range=(1, q_end), s_range=(s_start, num_pages),
                               course=course)
    success = extractor.run()
    if not success:
        update_paper_status(course, year, school, "failed")
        sys.exit(1)

    suffix = "_3U" if course == "ext1" else "_4U"
    output_dir = os.path.join(REPO_ROOT, "extraction", "question_bank", course, year, school + suffix)
    update_paper_status(course, year, school, "raw_extracted")
    print(f"\nExtraction complete. Output: {output_dir}\n")
    print("FOLDER STRUCTURE:")
    for root, dirs, files in os.walk(output_dir):
        level = root.replace(output_dir, "").count(os.sep)
        indent = "  " * level
        print(f"{indent}{os.path.basename(root)}/")
        for f in sorted(files):
            print(f"{indent}  {f}")
    print("\nPipeline done. Ready for transcription.")

if __name__ == "__main__":
    main()
