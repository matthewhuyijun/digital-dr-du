import os
import re
import shutil
import pypdf
import pdfplumber
from PIL import Image

PROJECT_BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TRIAL_BASE = os.path.join(PROJECT_BASE, "test_papers")

class PaperExtractor:
    def __init__(self, pdf_path, exam_year, school_name, q_range=(1, 13), s_range=(14, 24), course="ext2"):
        self.pdf_path = pdf_path
        self.exam_year = str(exam_year)
        self.q_start, self.q_end = q_range
        self.s_start, self.s_end = s_range
        self.course = course
        
        # Ensure we have a distinct school name for ext1 vs ext2
        suffix = "_3U" if course == "ext1" else "_4U"
        if exam_year and not school_name.endswith("_3U") and not school_name.endswith("_4U") and not "Ext1" in school_name and not "Ext2" in school_name:
            self.school_name = school_name + suffix
        else:
            self.school_name = school_name
        
        # Output directory structure
        self.output_dir = os.path.join(PROJECT_BASE, "extraction", "question_bank", self.course, self.exam_year, self.school_name)
        os.makedirs(self.output_dir, exist_ok=True)
        
    def run(self):
        print(f"\n==================================================")
        print(f"RUNNING PIPELINE: {self.school_name} ({self.exam_year})")
        print(f"==================================================")
        
        if not os.path.exists(self.pdf_path):
            print(f"Error: PDF not found at {self.pdf_path}")
            return False
            
        # 1. Render Question and Solution Pages to PNGs
        self.render_pdf_pages()
        
        # 2. Extract Questions and Diagrams
        self.extract_questions()
        
        # 3. Process Solutions
        self.process_solutions()
        
        # Update registry status
        try:
            # Add extraction directory to system path just in case
            import sys
            parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            sys.path.append(parent_dir)
            from registry_tool import update_paper_status
            
            clean_school = self.school_name.replace("_3U", "").replace("_4U", "")
            update_paper_status(self.course, self.exam_year, clean_school, "raw_extracted")
        except Exception as e:
            print(f"Warning: Failed to update registry status: {e}")
            
        print(f"Pipeline finished successfully for {self.school_name}!")
        return True

    def render_pdf_pages(self):
        # We render both questions and solutions locally inside the project folder for reference
        from pdf2image import convert_from_path
        
        print("\n--- STEP 1: Rendering PDF pages locally ---")
        self.rendered_q_dir = os.path.join(self.output_dir, "_temp_questions")
        self.rendered_s_dir = os.path.join(self.output_dir, "_temp_solutions")
        os.makedirs(self.rendered_q_dir, exist_ok=True)
        os.makedirs(self.rendered_s_dir, exist_ok=True)
        
        # Render questions
        print(f"Rendering questions (pages {self.q_start}-{self.q_end})...")
        q_pages = convert_from_path(self.pdf_path, dpi=150, first_page=self.q_start, last_page=self.q_end)
        for i, page in enumerate(q_pages):
            page.save(os.path.join(self.rendered_q_dir, f"page_{self.q_start+i:02d}.png"), "PNG")
            
        # Render solutions
        print(f"Rendering solutions (pages {self.s_start}-{self.s_end})...")
        s_pages = convert_from_path(self.pdf_path, dpi=150, first_page=self.s_start, last_page=self.s_end)
        for i, page in enumerate(s_pages):
            page.save(os.path.join(self.rendered_s_dir, f"page_{self.s_start+i:02d}.png"), "PNG")
        print("Rendering complete!")

    def extract_questions(self):
        print("\n--- STEP 2: Extracting questions & diagrams via first principles ---")
        
        with pdfplumber.open(self.pdf_path) as pdf:
            # We scan pages corresponding to questions
            for idx in range(self.q_start - 1, self.q_end):
                page_num = idx + 1
                page = pdf.pages[idx]
                text = page.extract_text() or ""
                
                # Check which major questions are present on this page
                # HSC trials have Question 11, 12, 13, 14 (Ext 1) or 11-16 (Ext 2)
                q_pattern = r'Question\s+(1[1-4])' if self.course == "ext1" else r'Question\s+(1[1-6])'
                major_q_matches = re.findall(q_pattern, text)
                
                if not major_q_matches:
                    # Let's see if this page is a continuation page of a previously active question
                    # We can check the top of the page text
                    cont_pattern = r'Question\s+(1[1-4])\s+\(continued\)' if self.course == "ext1" else r'Question\s+(1[1-6])\s+\(continued\)'
                    cont_match = re.search(cont_pattern, text)
                    if cont_match:
                        major_q_matches = [cont_match.group(1)]
                
                print(f"Page {page_num:02d}: Detected Question(s) {major_q_matches}")
                
                # If we detect questions, let's look for diagrams
                self.extract_diagrams_for_page(page, page_num)
                
                # Save the verbatim text of this page for reference
                page_text_path = os.path.join(self.output_dir, f"_temp_questions", f"page_{page_num:02d}_text.txt")
                with open(page_text_path, "w") as f:
                    f.write(text)

    def extract_diagrams_for_page(self, page, page_num, padding=12):
        # Gather all graphical elements
        drawings = []
        for line in page.lines:
            if abs(line['x1'] - line['x0']) > page.width * 0.8:
                continue
            drawings.append({'type': 'line', 'top': line['top'], 'bottom': line['bottom'], 'x0': line['x0'], 'x1': line['x1']})
            
        for rect in page.rects:
            if abs(rect['x1'] - rect['x0']) > page.width * 0.8:
                continue
            drawings.append({'type': 'rect', 'top': rect['top'], 'bottom': rect['bottom'], 'x0': rect['x0'], 'x1': rect['x1']})
            
        for curve in page.curves:
            if abs(curve['x1'] - curve['x0']) > page.width * 0.8:
                continue
            drawings.append({'type': 'curve', 'top': curve['top'], 'bottom': curve['bottom'], 'x0': curve['x0'], 'x1': curve['x1']})
            
        for img in page.images:
            drawings.append({'type': 'image', 'top': img['top'], 'bottom': img['bottom'], 'x0': img['x0'], 'x1': img['x1']})
            
        if not drawings:
            return
            
        # Cluster drawings vertically
        sorted_draws = sorted(drawings, key=lambda d: d['top'])
        clusters = []
        current_cluster = [sorted_draws[0]]
        
        for d in sorted_draws[1:]:
            cluster_bottom = max(obj['bottom'] for obj in current_cluster)
            if d['top'] - cluster_bottom < 35:
                current_cluster.append(d)
            else:
                clusters.append(current_cluster)
                current_cluster = [d]
        if current_cluster:
            clusters.append(current_cluster)
            
        # Save valid diagrams
        diag_idx = 1
        for cluster in clusters:
            c_top = min(obj['top'] for obj in cluster)
            c_bot = max(obj['bottom'] for obj in cluster)
            c_left = min(obj['x0'] for obj in cluster)
            c_right = max(obj['x1'] for obj in cluster)
            height = c_bot - c_top
            
            # Diagram height must be > 40 points to ignore division lines, square roots, etc.
            if height > 40:
                draw_top = max(0, c_top - padding)
                draw_bot = min(page.height, c_bot + padding)
                draw_left = max(0, c_left - padding)
                draw_right = min(page.width, c_right + padding)
                
                if draw_top < draw_bot and draw_left < draw_right:
                    diag_path = os.path.join(self.output_dir, f"page_{page_num:02d}_diagram_{diag_idx}.png")
                    cropped_page = page.crop((draw_left, draw_top, draw_right, draw_bot))
                    cropped_im = cropped_page.to_image(resolution=200)
                    cropped_im.save(diag_path)
                    print(f"  [DIAGRAM SAVED]: Page {page_num} -> {os.path.basename(diag_path)} (Height: {height:.1f} pt)")
                    diag_idx += 1


    def process_solutions(self):
        print("\n--- STEP 3: Processing Solutions ---")
        
        # Save solution pages for reference
        # The user can view these PNGs directly in Antigravity or we can use them for transcription
        print(f"Copied rendered solution PNG pages {self.s_start}-{self.s_end} to the output dir.")
        for p_num in range(self.s_start, self.s_end + 1):
            src_png = os.path.join(self.rendered_s_dir, f"page_{p_num:02d}.png")
            dest_png = os.path.join(self.output_dir, f"solution_page_{p_num:02d}.png")
            if os.path.exists(src_png):
                shutil.copy(src_png, dest_png)
                
        # If it is Baulkham Hills (or has clean typed solutions), extract the text flow as well
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                for idx in range(self.s_start - 1, self.s_end):
                    page_num = idx + 1
                    page = pdf.pages[idx]
                    text = page.extract_text()
                    if text and len(text.strip()) > 50:
                        sol_text_path = os.path.join(self.output_dir, f"solution_page_{page_num:02d}_text.txt")
                        with open(sol_text_path, "w") as f:
                            f.write(text)
                        print(f"  [SOLUTION TEXT SAVED]: Page {page_num} -> text extracted successfully.")
        except Exception as e:
            print(f"Warning: Failed to extract typed solutions text: {e}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 5:
        pdf_path = sys.argv[1]
        course = sys.argv[2]
        year = int(sys.argv[3])
        school = sys.argv[4]
        q_start = int(sys.argv[5]) if len(sys.argv) >= 6 else 1
        q_end = int(sys.argv[6]) if len(sys.argv) >= 7 else 13
        s_start = int(sys.argv[7]) if len(sys.argv) >= 8 else 14
        s_end = int(sys.argv[8]) if len(sys.argv) >= 9 else 24
        extractor = PaperExtractor(pdf_path, year, school, q_range=(q_start, q_end), s_range=(s_start, s_end), course=course)
        extractor.run()
    else:
        print("Usage: pipeline.py <pdf_path> <course> <year> <school> [q_start] [q_end] [s_start] [s_end]")
