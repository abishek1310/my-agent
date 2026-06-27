# ADLC Worksheet — Agent Development Life Cycle

## 1. Scope
**Problem:** Users need to extract and summarize content from PDF documents without manual copy-paste.
**Target user:** Anyone dealing with research papers, reports, or contracts.
**Success criterion:** Given a PDF path, the agent returns a clean markdown summary in under 10 seconds.

## 2. Design
**Agent type:** Single deep agent with two tools (extract_pdf, summarize_text).
**Skill:** `my-skill` — wraps the extraction logic; validated with skills-ref.
**Model routing:** Claude for planning; Llama 3.1 for tool calls. See model-rationale.md.
**Data flow:** User provides PDF path → extract_pdf reads it → LLM summarizes → markdown output.

## 3. Build
<!-- Fill this in during the hackathon -->
- [ ] extract.py working end-to-end
- [ ] agent.py completes one real PDF run
- [ ] SKILL.md passes skills-ref validate

## 4. Evaluate
<!-- Fill this in during the hackathon -->
- Test input: a real PDF (research paper, invoice, etc.)
- Expected output: accurate bullet-point summary
- Edge cases: scanned PDF (OCR needed), multi-column layout, empty pages

## 5. Deploy
- Public GitHub repo with MIT license
- README with install instructions and usage example
- SKILL.md in repo root for skills-ref validation

## 6. Observe
<!-- After demo -->
- Did the extraction miss any content?
- Was the summary accurate?
- Latency acceptable?

## 7. Iterate
<!-- After demo -->
- Add OCR fallback for scanned PDFs (pytesseract)
- Add table extraction (pdfplumber supports this)
- Add multi-file batch mode