"""
Script to bulk index processed documents into the FAISS vector store.
"""
import json
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from src.indexer import DocumentIndexer
from src.config import OUTPUT_DIR
from colorama import init, Fore

init(autoreset=True)

def main():
    print(f"{Fore.CYAN}{'='*80}")
    print(f"{Fore.CYAN}LEGAL DOCUMENT INDEXER")
    print(f"{Fore.CYAN}Using LegalBERT Embeddings & FAISS")
    print(f"{Fore.CYAN}{'='*80}\n")
    
    # Initialize Indexer
    try:
        indexer = DocumentIndexer()
        print(f"{Fore.GREEN}✓ Indexer initialized successfully")
    except Exception as e:
        print(f"{Fore.RED}✗ Failed to initialize indexer: {e}")
        sys.exit(1)
        
    # Find processed files
    json_files = list(OUTPUT_DIR.glob("*_processed.json"))
    
    if not json_files:
        print(f"{Fore.YELLOW}No processed documents found in {OUTPUT_DIR}")
        return
        
    print(f"{Fore.WHITE}Found {len(json_files)} documents to index.\n")
    
    # Ask to clear existing index?
    # For simplicity, we append. FAISS IndexFlatIP allows duplicates if we aren't careful, 
    # but our VectorStore saves/loads state.
    # Ideally we'd deduplicate or clear. 
    # Let's perform a fresh index for this script to ensure consistency.
    print(f"{Fore.YELLOW}Note: This will append to the existing index. If re-indexing same docs, duplicates may occur.")
    # In a real app we'd check IDs.
    
    for i, file_path in enumerate(json_files, 1):
        print(f"{Fore.WHITE}Processing {i}/{len(json_files)}: {file_path.name}...")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                doc_data = json.load(f)
            
            indexer.index_document(doc_data)
            print(f"{Fore.GREEN}  ✓ Indexed {len(doc_data.get('clauses', []))} clauses")
            
        except Exception as e:
            print(f"{Fore.RED}  ✗ Failed to index: {e}")
            
    print(f"\n{Fore.GREEN}{'='*80}")
    print(f"Index Update Complete!")
    print(f"Total Vectors: {indexer.vector_store.index.ntotal}")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    main()
