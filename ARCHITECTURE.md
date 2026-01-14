# System Architecture Overview

## Processing Pipeline

```
INPUT DOCUMENT (PDF/DOCX/TXT)
       ↓
[1] DOCUMENT PARSER
    ├─ PDFParser (PyMuPDF)
    ├─ DOCXParser (python-docx)
    └─ TXTParser (chardet)
       ↓
    RAW TEXT + METADATA
       ↓
[2] TEXT CLEANER
    ├─ Remove standalone page numbers
    ├─ Normalize whitespace
    ├─ Preserve 95%+ content
    └─ Calculate preservation stats
       ↓
    CLEANED TEXT
       ↓
[3] CLAUSE SEGMENTER
    ├─ Detect section boundaries
    ├─ Split by paragraphs
    ├─ Group related sentences
    └─ Assign unique IDs
       ↓
    SEGMENTED CLAUSES (with positions)
       ↓
[4] CLAUSE CLASSIFIER
    ├─ Match keywords per category
    ├─ Apply regex patterns
    ├─ Calculate confidence scores
    └─ Extract matched keywords
       ↓
    CLASSIFIED CLAUSES
       ↓
OUTPUT: Structured JSON
        + Logs + Checkpoints
```

## Module Responsibilities

### Document Processor (`document_processor.py`)
- **Role**: Orchestrator
- **Functions**:
  - Routes documents to appropriate parsers
  - Manages pipeline flow
  - Coordinates logging
  - Saves intermediate results
  - Creates checkpoints

### Parsers (`parsers/`)
- **PDF Parser**: PyMuPDF text extraction, metadata
- **DOCX Parser**: python-docx paragraph extraction, tables
- **TXT Parser**: Encoding detection, plain text reading

### Text Cleaner (`text_cleaner.py`)
- **Role**: Conservative text normalization
- **Functions**:
  - Remove artifacts (page numbers)
  - Normalize formatting
  - Calculate preservation metrics
  - Verify content preservation

### Clause Segmenter (`clause_segmenter.py`)
- **Role**: Legal clause detection
- **Functions**:
  - Detect section patterns
  - Split paragraphs intelligently
  - Preserve context
  - Track positions

### Clause Classifier (`clause_classifier.py`)
- **Role**: Categorization engine
- **Functions**:
  - Multi-category classification
  - Keyword matching
  - Pattern recognition
  - Confidence scoring

### Logger (`utils/logger.py`)
- **Role**: Comprehensive tracking
- **Functions**:
  - Step-by-step logging
  - Content preview logging
  - Checkpoint creation
  - Summary generation

## Data Flow

```
File Path
    ↓
Parser.extract_text()
    ↓
{
  raw_text: str,
  metadata: dict,
  page_texts: list
}
    ↓
TextCleaner.clean()
    ↓
{
  cleaned_text: str,
  stats: dict (preservation_rate)
}
    ↓
ClauseSegmenter.segment()
    ↓
[
  {
    clause_id: str,
    text: str,
    start_position: int,
    end_position: int
  },
  ...
]
    ↓
ClauseClassifier.classify()
    ↓
[
  Clause(
    clause_id: str,
    text: str,
    classification: str,
    confidence: float,
    keywords: list,
    start_position: int,
    end_position: int
  ),
  ...
]
    ↓
ProcessedDocument(
  document_id: str,
  metadata: DocumentMetadata,
  raw_text: str,
  cleaned_text: str,
  clauses: List[Clause],
  processing_steps: List[ProcessingStep],
  statistics: dict
)
```

## Key Design Principles

1. **Zero Content Loss**
   - Every step preserves content
   - Verification at each stage
   - Preservation rate tracking

2. **Full Auditability**
   - Comprehensive logging
   - Checkpoint support
   - Intermediate file saving

3. **Transparency**
   - Step-by-step console output
   - Detailed logs and previews
   - Verifiable results

4. **Modularity**
   - Independent components
   - Easy to customize
   - Extensible architecture

5. **Robustness**
   - Error handling
   - Graceful degradation
   - Resume capability

## File Organization

```
lexichain/
├── src/
│   ├── __init__.py
│   ├── config.py                  [Configuration]
│   ├── document_processor.py       [Main orchestrator]
│   ├── text_cleaner.py            [Text normalization]
│   ├── clause_segmenter.py        [Clause extraction]
│   ├── clause_classifier.py       [Categorization]
│   │
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── pdf_parser.py          [PDF handling]
│   │   ├── docx_parser.py         [DOCX handling]
│   │   └── txt_parser.py          [TXT handling]
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── document_model.py      [Pydantic models]
│   │
│   └── utils/
│       ├── __init__.py
│       └── logger.py              [Logging system]
│
├── input_documents/               [User input]
├── output_results/                [Processed docs]
│   └── intermediate/             [Step verification]
├── logs/                          [Processing logs]
├── checkpoints/                   [Resume points]
│
├── process_documents.py           [Main script]
├── view_results.py               [Result viewer]
├── requirements.txt              [Dependencies]
├── README.md                     [Documentation]
├── USAGE_GUIDE.md               [User guide]
└── QUICK_START.md               [Quick reference]
```

## Future Extension Points

### 1. LegalBERT Integration
- Add `embeddings_generator.py`
- Generate clause embeddings
- Store in vector format

### 2. FAISS Vector Database
- Add `vector_store.py`
- Create FAISS index
- Implement semantic search

### 3. Risk Detection
- Add `risk_analyzer.py`
- Pattern-based risk detection
- ML-based risk scoring

### 4. Multi-document Analysis
- Add `document_comparator.py`
- Cross-document clause matching
- Contradiction detection

### 5. API Layer (already prepared)
- FastAPI endpoints in `main.py`
- Document upload/retrieval
- Clause search API

## Technologies Used

- **PyMuPDF**: PDF text extraction
- **python-docx**: DOCX parsing
- **chardet**: Encoding detection
- **Pydantic**: Data validation
- **colorlog**: Colored logging
- **colorama**: Terminal colors
- **JSON**: Data serialization
- **Python pathlib**: File handling
