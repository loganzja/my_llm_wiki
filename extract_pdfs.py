#!/usr/bin/env python3
import pdfplumber
import sys
import os

pdf_files = [
    ("raw/财富增长/如何看待2025年的股市、债市和楼市.pdf", "pdf1_财富增长.txt"),
    ("raw/身体健康/训练宝典.pdf", "pdf2_身体健康.txt"),
    ("raw/财富增长/老王_2026展望.pdf", "pdf3_老王展望.txt")
]

for pdf_path, output_name in pdf_files:
    if os.path.exists(pdf_path):
        print(f"Processing: {pdf_path}")
        full_text = []
        full_text.append(f"# {pdf_path}\n")
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for i, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        full_text.append(f"\n## Page {i}\n")
                        full_text.append(text)
            # Save to file
            with open(output_name, 'w', encoding='utf-8') as f:
                f.write('\n'.join(full_text))
            print(f"  Saved to: {output_name}")
        except Exception as e:
            print(f"  Error: {e}")
    else:
        print(f"File not found: {pdf_path}")
