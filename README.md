# PII Redaction Tool

## Overview

This project detects Personally Identifiable Information (PII) in a PDF document and replaces it with realistic fake values while preserving the document's textual content in a DOCX file.

The solution uses Microsoft Presidio for PII detection and Faker for generating consistent fake replacements.

---

## Features

- Extracts text from PDF using PyMuPDF
- Detects PII using Microsoft Presidio
- Replaces detected PII with realistic fake values
- Maintains consistent replacements throughout the document
- Generates a redacted DOCX document

---

## Technologies Used

- Python
- Microsoft Presidio
- Faker
- PyMuPDF
- python-docx
- spaCy

---

## Project Structure

```
PII-Redaction-Tool/
│
├── input/
├── output/
├── src/
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

---

## Run

```bash
python main.py
```

The redacted document will be generated inside the `output` folder.

---

## Approach

1. Extract text from the PDF.
2. Detect PII entities using Microsoft Presidio.
3. Generate realistic fake replacements using Faker.
4. Replace detected entities while preserving consistency.
5. Save the redacted content as a DOCX document.

---

## Limitations

- Detection quality depends on Presidio's recognizers.
- OCR-based PDFs are not supported.
- Complex document formatting is not preserved because the output is generated as a DOCX document.