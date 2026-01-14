# Legal Document Processing System

An intelligent document processing platform for legal documents with clause extraction, segmentation, and classification capabilities.

## Features

- **Multi-format Support**: Process PDF, DOCX, and TXT files
- **Content Preservation**: Zero content deletion during processing
- **Intelligent Clause Extraction**: Automatically segment documents into meaningful clauses
- **Clause Classification**: Categorize clauses (Indemnification, Termination, Liability, etc.)
- **Step-by-Step Verification**: Interactive mode shows processing at each step
- **Comprehensive Logging**: Detailed logs with checkpoint support for resume capability
- **Structured Output**: JSON output with all extracted data

## Quick Start

### 1. Installation

```bash
cd c:\Users\M S I\Downloads\project\lexichain

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy language model (optional for future enhancements)
# python -m spacy download en_core_web_lg
```

### 2. Add Documents for Processing

Place your legal documents (PDF, DOCX, or TXT) in the `input_documents` folder:

```
lexichain/
├── input_documents/        ← Put your documents here
│   ├── contract.pdf
│   ├── agreement.docx
│   └── nda.txt
```

### 3. Process Documents

```bash
python process_documents.py
```

The system will:
1. ✓ Extract raw text from all documents
2. ✓ Clean text (preserving all meaningful content)
3. ✓ Segment into clauses
4. ✓ Classify each clause
5. ✓ Save results with detailed logs

## Output Structure

```
lexichain/
├── output_results/
│   ├── contract_processed.json       ← Final processed document
│   └── intermediate/                 ← Step-by-step results
│       ├── contract_raw_text.txt
│       ├── contract_cleaned_text.txt
│       └── contract_clauses_raw.txt
├── logs/
│   ├── contract_20260114_001234.log  ← Detailed processing log
│   ├── summary_contract.json         ← Processing summary
│   └── checkpoint_contract.json      ← Resume checkpoint
```

## Processed Document JSON Structure

```json
{
  "document_id": "uuid",
  "metadata": {
    "filename": "contract.pdf",
    "file_type": ".pdf",
    "total_pages": 15,
    "total_characters": 45231,
    "total_words": 7834
  },
  "raw_text": "... complete original text ...",
  "cleaned_text": "... cleaned but complete text ...",
  "clauses": [
    {
      "clause_id": "uuid",
      "text": "The parties agree to indemnify...",
      "classification": "Indemnification",
      "confidence": 0.85,
      "keywords": ["indemnify", "hold harmless", "defend"],
      "start_position": 1234,
      "end_position": 1567
    }
  ],
  "statistics": {
    "total_clauses": 42,
    "classification_distribution": {
      "Indemnification": 5,
      "Termination": 3,
      "Liability": 7,
      "General": 27
    }
  }
}
```

## Clause Categories

The system classifies clauses into the following categories:

- **Indemnification**: Protection against losses and liabilities
- **Termination**: Contract ending conditions and procedures
- **Liability**: Responsibility limitations and disclaimers
- **Warranties**: Guarantees and representations
- **Confidentiality**: Non-disclosure and proprietary information
- **Payment**: Financial terms and obligations
- **Dispute Resolution**: Arbitration, mediation, governing law
- **Force Majeure**: Unforeseeable circumstances
- **Intellectual Property**: Copyright, patents, trademarks
- **General**: Miscellaneous or unclassified clauses

## Logging & Resume Capability

Each document processing generates detailed logs:

- **Processing Log**: Complete step-by-step execution log
- **Summary JSON**: High-level processing summary
- **Checkpoint JSON**: State snapshot for resume capability

If processing is interrupted, you can review the checkpoint file to see what was completed.

## Configuration

Edit `src/config.py` to customize:

- `PRESERVE_ALL_CONTENT`: Ensure no content deletion (default: True)
- `INTERACTIVE_VERIFICATION`: Show step-by-step results (default: True)
- `ENABLE_CHECKPOINTS`: Save processing checkpoints (default: True)
- `LOG_LEVEL`: Logging verbosity (default: INFO)

## Next Steps

This module prepares documents for:

1. **LegalBERT Embeddings**: Generate semantic embeddings for each clause
2. **FAISS Vector Database**: Create searchable vector index
3. **Semantic Search**: Query documents by semantic similarity
4. **Risk Detection**: Analyze clauses for potential risks

## Troubleshooting

**Issue**: No documents found
- Make sure files are in the `input_documents` folder
- Check file extensions are .pdf, .docx, or .txt

**Issue**: PDF extraction is empty
- PDF might be scanned (image-based)
- Install Tesseract OCR for scanned PDFs

**Issue**: Too much content removed during cleaning
- Check logs for preservation rate
- Adjust cleaning logic in `src/text_cleaner.py`

## License

MIT License
