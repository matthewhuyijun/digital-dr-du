import os
import subprocess
import glob

def run_ocr():
    q_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/_temp_questions"
    s_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial"
    output_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/scratch/ocr_results"
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. OCR question pages 6 to 14
    print("Running OCR on Question pages...")
    for page_num in range(6, 15):
        png_path = os.path.join(q_dir, f"page_{page_num:02d}.png")
        if os.path.exists(png_path):
            txt_path = os.path.join(output_dir, f"question_page_{page_num:02d}")
            print(f"OCR: {png_path} -> {txt_path}.txt")
            subprocess.run(["/opt/homebrew/bin/tesseract", png_path, txt_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
    # 2. OCR solution pages 15 to 65
    print("\nRunning OCR on Solution pages...")
    for page_num in range(15, 66):
        png_path = os.path.join(s_dir, f"solution_page_{page_num:02d}.png")
        if os.path.exists(png_path):
            txt_path = os.path.join(output_dir, f"solution_page_{page_num:02d}")
            print(f"OCR: {png_path} -> {txt_path}.txt")
            subprocess.run(["/opt/homebrew/bin/tesseract", png_path, txt_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    run_ocr()
