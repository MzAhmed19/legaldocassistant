"""
Semantic Search Interface
Query the legal document database using natural language.
"""
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

import numpy as np
from src.indexer import DocumentIndexer # Use indexer to get access to embedder/store
from colorama import init, Fore, Style

init(autoreset=True)

def main():
    print(f"{Fore.CYAN}{'='*80}")
    print(f"{Fore.CYAN}LEGAL SEMANTIC SEARCH")
    print(f"{Fore.CYAN}{'='*80}\n")
    
    try:
        # We reuse DocumentIndexer to initialize the stack, 
        # but we could just instantiate Embedder and VectorStore separately.
        # Indexer constructs both.
        indexer = DocumentIndexer()
        print(f"{Fore.GREEN}✓ Search Engine Ready")
        print(f"{Fore.WHITE}Total Indexed Clauses: {indexer.vector_store.index.ntotal}\n")
        
        if indexer.vector_store.index.ntotal == 0:
            print(f"{Fore.RED}Index is empty! Run 'python index_documents.py' first.")
            return

    except Exception as e:
        print(f"{Fore.RED}Failed to initialize: {e}")
        sys.exit(1)
        
    print("Type 'exit' to quit.\n")
    
    while True:
        try:
            query = input(f"{Fore.YELLOW}Enter search query: {Style.RESET_ALL}").strip()
            if not query:
                continue
            if query.lower() in ('exit', 'quit'):
                break
                
            # 1. Embed Query
            query_vec = indexer.embedder.embed_text(query)
            
            # 2. Search
            results = indexer.vector_store.search(query_vec, k=5)
            
            # 3. Display
            print(f"\n{Fore.GREEN}Top 5 Results:")
            print(f"{Fore.CYAN}{'-'*80}")
            
            for i, (meta, score) in enumerate(results, 1):
                # Cosine Similarity score is usually 0-1 (if normalized)
                # FAISS IndexFlatIP returns dot product. 
                # Since we normalized both, dot product == cosine similarity.
                
                print(f"{Fore.WHITE}{i}. {Fore.MAGENTA}[Score: {score:.4f}] {Fore.YELLOW}{meta['filename']}")
                print(f"   {Fore.CYAN}Clause {meta.get('clause_number', '')}: {meta.get('clause_title', 'Untitled')}")
                print(f"   {Fore.BLUE}Type: {meta.get('clause_type', 'N/A')}")
                print(f"   {Fore.WHITE}{meta['text'][:300].replace(chr(10), ' ')}...")
                print(f"{Fore.CYAN}{'-'*80}")
            print("\n")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"{Fore.RED}Search Error: {e}")

if __name__ == "__main__":
    main()
