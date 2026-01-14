# USAGE GUIDE - Legal Document Processing System

## 🎉 System is Ready to Use!

The document processing platform has been successfully built and tested. Here's everything you need to know:

## 📁 Project Structure

```
lexichain/
├── input_documents/          ← PUT YOUR PDFs HERE
│   ├── sample_nda.txt       (working example)
│   └── README.txt
│
├── output_results/           ← PROCESSED DOCUMENTS SAVED HERE
│   ├── sample_nda_processed.json
│   └── intermediate/         (step-by-step results)
│       ├── sample_nda_raw_text.txt
│       ├── sample_nda_cleaned_text.txt
│       └── sample_nda_clauses_raw.txt
│
├── logs/                     ← DETAILED LOGS FOR VERIFICATION
│   ├── sample_nda_20260114_003221.log
│   ├── summary_sample_nda.json
│   └── checkpoint_sample_nda.json
│
├── src/                      ← SOURCE CODE
│   ├── parsers/             (PDF, DOCX, TXT)
│   ├── models/              (Data structures)
│   ├── utils/               (Logger)
│   ├── document_processor.py
│   ├── text_cleaner.py
│   ├── clause_segmenter.py
│   └── clause_classifier.py
│
├── process_documents.py      ← MAIN SCRIPT TO RUN
└── view_results.py          ← VIEW PROCESSED RESULTS
```

## 🚀 How to Process Your Documents

### Step 1: Add Your PDF/DOCX/TXT Files

Copy your legal documents to the `input_documents` folder:

```powershell
# Example: Copy a PDF
Copy-Item "C:\path\to\your\contract.pdf" "C:\Users\M S I\Downloads\project\lexichain\input_documents\"
```

### Step 2: Run the Processor

```powershell
cd "C:\Users\M S I\Downloads\project\lexichain"
.\venv\Scripts\activate
python process_documents.py
```

### Step 3: View Results

```powershell
python view_results.py
```

## 📊 What You Get

### 1. **Processed JSON File** 
Located in `output_results/your_document_processed.json`

Contains:
- ✅ Complete raw text (NOTHING DELETED!)
- ✅ Cleaned text (minimal cleanup, >95% preserved)
- ✅ All extracted clauses with IDs
- ✅ Classification for each clause
- ✅ Confidence scores
- ✅ Matched keywords
- ✅ Clause positions in document

### 2. **Intermediate Files**
Located in `output_results/intermediate/`

For verification at each step:
- `*_raw_text.txt` - Original extracted text
- `*_cleaned_text.txt` - After cleaning
- `*_clauses_raw.txt` - Segmented clauses (JSON)

### 3. **Detailed Logs**
Located in `logs/`

- Full processing log with timestamps
- Summary JSON with statistics
- Checkpoint JSON (for resume)

## 🔍 Verification Process

The system shows you step-by-step what it's doing:

```
Step 1: Document Parsing
✓ Raw text extracted: 45,231 characters
✓ Preview shown in console
✓ Saved to intermediate/raw_text.txt

Step 2: Text Cleaning
✓ Preservation rate: 97.5%
✓ Only removed: 12 standalone page numbers
✓ Preview shown in console
✓ Saved to intermediate/cleaned_text.txt

Step 3: Clause Segmentation
✓ Extracted: 36 clauses
✓ Each clause shown with preview
✓ Saved to intermediate/clauses_raw.txt

Step 4: Classification
✓ Classified all 36 clauses
✓ Distribution shown:
  - Confidentiality: 8 clauses
  - Indemnification: 3 clauses
  - Termination: 2 clauses
  - etc.
```

## 📋 Example Output

From the sample NDA:

```json
{
  "clause_id": "abc-123",
  "text": "The Receiving Party agrees to indemnify, defend, and hold harmless...",
  "classification": "Indemnification",
  "confidence": 0.85,
  "keywords": ["indemnify", "defend", "hold harmless"],
  "start_position": 4521,
  "end_position": 4892
}
```

## 🛡️ Content Preservation Guarantee

**CRITICAL FEATURE**: The system NEVER deletes meaningful content!

What it removes (conservatively):
- Standalone page numbers (e.g., "- 5 -" on its own line)
- Excessive blank lines (reduces 4+ to 3)
- Excessive whitespace (reduces 3+ spaces to 2)

What it ALWAYS preserves:
- ✅ ALL legal text and clauses
- ✅ Section numbers and headings
- ✅ Paragraph structure
- ✅ Tables and lists
- ✅ Signatures and dates
- ✅ Formatting context

**Verification**: Check `preservation_rate` in logs - should be >90%!

## 📝 Logs Explained

### Processing Log
Every action is logged with timestamp:
```
2026-01-14 00:32:21 | INFO | STEP: Document Parsing | STATUS: STARTED
2026-01-14 00:32:21 | INFO | STEP: Document Parsing | STATUS: SUCCESS
2026-01-14 00:32:21 | DEBUG | DETAILS: {"characters_extracted": 45231}
```

### Checkpoint File
If processing stops, you can see exactly where:
```json
{
  "timestamp": "2026-01-14T00:32:21",
  "document": "contract",
  "step": "segmentation_complete",
  "total_clauses": 36
}
```

### Summary File
Quick overview of processing:
```json
{
  "total_steps": 4,
  "completed_at": "2026-01-14T00:32:25",
  "steps": [
    {"step_name": "Document Parsing", "status": "SUCCESS"},
    {"step_name": "Text Cleaning", "status": "SUCCESS"},
    ...
  ]
}
```

## 🎯 Clause Classifications

Categories detected:

1. **Indemnification** - Protection, liability coverage
2. **Termination** - Ending conditions, cancellation
3. **Liability** - Limitations, disclaimers
4. **Warranties** - Guarantees, representations
5. **Confidentiality** - NDAs, proprietary info
6. **Payment** - Financial terms
7. **Dispute Resolution** - Arbitration, governing law
8. **Force Majeure** - Unforeseen circumstances
9. **Intellectual Property** - Copyright, patents
10. **General** - Everything else

## 🔧 Customization

### Add More Clause Categories

Edit `src/clause_classifier.py`:

```python
self.categories['Your Category'] = {
    'keywords': ['keyword1', 'keyword2'],
    'patterns': [r'regex_pattern']
}
```

### Adjust Text Cleaning

Edit `src/text_cleaner.py`:

```python
# Make cleaning more or less aggressive
self.page_number_pattern = r'your_pattern'
```

### Change Segmentation Logic

Edit `src/clause_segmenter.py`:

```python
# Modify how clauses are split
self.section_patterns = [...]
```

## 🚨 Troubleshooting

**No clauses extracted?**
- Check intermediate files to see raw text
- Document might need different segmentation logic
- Review logs for errors

**Classification confidence low?**
- Expected for general clauses
- Add more keywords to categories
- Consider using LegalBERT (next phase)

**Too much content removed?**
- Check preservation_rate in logs
- Should be >90%
- Adjust text_cleaner.py if needed

## 📈 Next Steps (Future Enhancements)

1. **LegalBERT Embeddings**
   - Generate semantic embeddings for each clause
   - Add to FAISS vector database

2. **FAISS Integration**
   - Create searchable vector index
   - Enable semantic search across documents

3. **Risk Detection**
   - Analyze clauses for potential risks
   - Flag concerning terms

4. **Multi-document Analysis**
   - Compare clauses across documents
   - Find contradictions

5. **Web Interface**
   - Upload documents via browser
   - Interactive clause review

## 💡 Tips

1. **Start Small**: Test with 1-2 documents first
2. **Review Logs**: Always check logs for verification
3. **Check Intermediate**: Use intermediate files to verify each step
4. **Preserve Originals**: Never delete your original documents
5. **Batch Processing**: Can process multiple documents at once

## 📞 Support

If you encounter issues:

1. Check the logs in `logs/` folder
2. Review intermediate files in `output_results/intermediate/`
3. Look for error messages in console output
4. Verify input documents are valid PDF/DOCX/TXT

## ✅ Success Criteria

Your processing is successful if:

- ✓ All input documents processed without errors
- ✓ Preservation rate >90% in logs
- ✓ Clauses make logical sense when reviewed
- ✓ Classification distribution looks reasonable
- ✓ No content missing when comparing raw vs cleaned text

---

**Remember**: This system is designed to NEVER delete your content. Every step is logged and verifiable. You can trust the output!
