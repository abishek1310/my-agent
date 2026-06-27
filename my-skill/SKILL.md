---
name: my-skill
description: Extracts text from PDF documents and returns it as clean markdown. Use this when the user uploads a PDF or asks to pull content, tables, or fields out of a PDF file.
---

# PDF Extraction Skill

## What this does
Takes a PDF path as input and returns the extracted text as markdown.

## How to use it
1. Run `scripts/extract.py <path-to-pdf>`.\n2. The script prints clean markdown to stdout.

## Gotchas
- Scanned PDFs need OCR first; this skill assumes a text-based PDF.
- Multi-column layouts may interleave; check output order.
