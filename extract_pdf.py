#!/usr/bin/env python3
import pdfplumber
import sys
import os

pdf_files = [
    "raw/财富增长/如何看待2025年的股市、债市和楼市.pdf",
    "raw/身体健康/训练宝典.pdf",
    "raw/财富增长/老王_2026展望.pdf"
]

for pdf_path in pdf_files:
    if os.path.exists(pdf_path):
        print(f"\n{'='*60}")
        print(f"FILE: {pdf_path}")
        print('='*60)
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for i, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        print(f"\n--- Page {i} ---")
                        print(text[:3000])  # Limit output per page
        except Exception as e:
            print(f"Error reading {pdf_path}: {e}")
    else:
        print(f"File not found: {pdf_path}")
