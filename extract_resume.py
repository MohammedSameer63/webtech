#!/usr/bin/env python3
import json
import re
from pathlib import Path

# Try to extract PDF using available libraries
def extract_pdf_text():
    pdf_path = Path('resume.pdf')
    
    if not pdf_path.exists():
        print("Error: resume.pdf not found")
        return None
    
    try:
        from PyPDF2 import PdfReader
        with open(pdf_path, 'rb') as file:
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
    except ImportError:
        try:
            import pdfplumber
            with pdfplumber.open(pdf_path) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text()
                return text
        except ImportError:
            print("Error: No PDF library available. Installing pdfplumber...")
            import subprocess
            import sys
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pdfplumber", "-q"])
            import pdfplumber
            with pdfplumber.open(pdf_path) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text()
                return text

def parse_resume(text):
    """Parse resume text and extract key information"""
    lines = text.split('\n')
    
    resume_data = {
        "full_name": None,
        "age_or_dob": None,
        "current_job_title": None,
        "email": None,
        "phone": None,
        "location": None,
        "professional_summary": None,
        "work_experience": [],
        "education": [],
        "skills": [],
        "certifications": [],
        "languages": [],
        "raw_text": text
    }
    
    # Extract email
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    email_match = re.search(email_pattern, text)
    if email_match:
        resume_data["email"] = email_match.group()
    
    # Extract phone
    phone_pattern = r'(?:\+?1[-.\s]?)?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}'
    phone_match = re.search(phone_pattern, text)
    if phone_match:
        resume_data["phone"] = phone_match.group()
    
    # Try to get name from first line
    if lines:
        potential_name = lines[0].strip()
        if potential_name and len(potential_name) > 2 and not any(c.isdigit() for c in potential_name):
            resume_data["full_name"] = potential_name
    
    return resume_data

# Extract and parse
pdf_text = extract_pdf_text()

if pdf_text:
    print("=== RESUME TEXT ===")
    print(pdf_text)
    print("\n=== PARSED DATA ===")
    resume_data = parse_resume(pdf_text)
    print(json.dumps(resume_data, indent=2, ensure_ascii=False))
else:
    print("Failed to extract PDF text")
