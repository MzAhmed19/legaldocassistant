"""
Interactive CLI for processing legal documents
Simple interface for document processing with step-by-step verification
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.document_processor import DocumentProcessor
from src.indexer import DocumentIndexer
from src.config import INPUT_DIR, OUTPUT_DIR


def main():
    """Main entry point for document processing"""
    
    print("\n" + "="*80)
    print("LEGAL DOCUMENT PROCESSING SYSTEM")
    print("Document Ingestion & Clause Extraction")
    print("="*80 + "\n")
    
    # Initialize processor
    processor = DocumentProcessor()
    
    # Initialize indexer
    try:
        print("Initializing Embedding Engine (LegalBERT)... This may take a moment.")
        indexer = DocumentIndexer()
        indexing_enabled = True
    except Exception as e:
        print(f"⚠️  Embedding Engine failed to load: {e}")
        print("    Indexing will be skipped.")
        indexing_enabled = False
    
    # Check for documents in input folder
    input_files = list(INPUT_DIR.glob("*"))
    valid_files = [f for f in input_files if f.suffix.lower() in ['.pdf', '.docx', '.txt']]
    
    if not valid_files:
        print(f"⚠️  No documents found in input folder: {INPUT_DIR}")
        print(f"\nPlease add PDF, DOCX, or TXT files to the 'input_documents' folder.")
        print(f"Then run this script again.\n")
        return
    
    print(f"Found {len(valid_files)} document(s) in input folder:\n")
    for idx, file in enumerate(valid_files, 1):
        size_mb = file.stat().st_size / (1024 * 1024)
        print(f"  {idx}. {file.name} ({size_mb:.2f} MB)")
    
    print("\n" + "-"*80)
    
    # Process each document
    for idx, file_path in enumerate(valid_files, 1):
        print(f"\n\nProcessing document {idx}/{len(valid_files)}: {file_path.name}")
        print("="*80 + "\n")
        
        try:
            # Process with interactive verification
            processed_doc = processor.process_document(
                str(file_path),
                interactive=True  # Show step-by-step verification
            )
            
            print(f"\n✓ Successfully processed: {file_path.name}")
            print(f"  - Total clauses extracted: {len(processed_doc.clauses)}")
            print(f"  - Raw text preserved: {len(processed_doc.raw_text)} chars")
            print(f"  - Cleaned text: {len(processed_doc.cleaned_text)} chars")
            
        except Exception as e:
            print(f"\n✗ Error processing {file_path.name}: {str(e)}")
            continue
            
        # Index document if enabled
        if indexing_enabled and 'processed_doc' in locals():
            try:
                print(f"\n→ Indexing clauses... ", end="", flush=True)
                indexer.index_document(processed_doc.to_json())
                print("Done!")
            except Exception as e:
                print(f"Failed: {e}")
    
    print("\n" + "="*80)
    print("PROCESSING COMPLETE!")
    print(f"Results saved in: {OUTPUT_DIR}")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
