# digital-dr-du — HSC Trial Paper Extraction

This project extracts, renders, and transcribes HSC Mathematics trial exam papers (Ext1/Ext2) into a LaTeX/Markdown question bank.

## Project structure
```
extraction/
  pipeline/         → Scripts for PDF→PNG rendering
  question_bank/    → Output: course/year/school/question (gitignored)
  registry.json     → Paper status tracking
  registry_tool.py  → CLI for registry management
  SUBAGENT_PROMPT_TEMPLATE.md → Transcription rules
test_papers/        → PDFs for Jules processing
jules_extract.py    → Jules-compatible extraction runner
```

## Setup (Jules VM)
```bash
pip install pypdf pdfplumber pillow pdf2image pyyaml
apt-get install -y poppler-utils
```

## Processing a paper

### Phase 1: Extract (script)
```
python3 jules_extract.py test_papers/ext1/2020/Manly\ 2020\ 3U\ Trials\ \&\ Solutions.pdf ext1 2020 Manly
```
Renders PDF pages to PNGs, extracts diagrams, creates folder structure under `extraction/question_bank/`.

### Phase 2: Transcribe (Jules reads PNGs)
For each question folder created, read the PNG images and write:
- `question.md` — YAML front-matter + LaTeX question
- `solution.md` — Scenario label + worked solution + marking guidelines

See `extraction/SUBAGENT_PROMPT_TEMPLATE.md` for transcription rules.

## Key rules
- NEVER modify `categories_whitelist.json` during transcription
- Statuses: pending → processing → raw_extracted → transcribed → approved
- All registry updates must be incremental
