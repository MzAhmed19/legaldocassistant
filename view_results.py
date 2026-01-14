"""
Viewer script to display processed document results
"""
import json
import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

def view_processed_document(json_file: str):
    """Display processed document in a readable format"""
    
    with open(json_file, 'r', encoding='utf-8') as f:
        doc = json.load(f)
    
    print(f"\n{Fore.CYAN}{'='*80}")
    print(f"{Fore.CYAN}PROCESSED DOCUMENT VIEWER")
    print(f"{Fore.CYAN}{'='*80}\n")
    
    # Metadata
    metadata = doc['metadata']
    print(f"{Fore.GREEN}📄 DOCUMENT METADATA:")
    print(f"{Fore.YELLOW}   Filename:       {metadata['filename']}")
    print(f"{Fore.YELLOW}   File Type:      {metadata['file_type']}")
    print(f"{Fore.YELLOW}   Processed At:   {metadata['processed_at']}")
    print(f"{Fore.YELLOW}   Total Characters: {metadata['total_characters']:,}")
    print(f"{Fore.YELLOW}   Total Words:    {metadata['total_words']:,}")
    
    # Statistics
    stats = doc['statistics']
    print(f"\n{Fore.GREEN}📊 PROCESSING STATISTICS:")
    print(f"{Fore.YELLOW}   Total Clauses:  {stats['total_clauses']}")
    cleaning = stats['cleaning_stats']
    print(f"{Fore.YELLOW}   Preservation Rate: {cleaning['preservation_rate']}")
    print(f"{Fore.YELLOW}   Text Preserved: {cleaning['final_length']:,} / {cleaning['original_length']:,} chars")
    
    # Classification Distribution
    print(f"\n{Fore.GREEN}🏷️  CLAUSE CLASSIFICATION:")
    dist = stats['classification_distribution']
    for category, count in sorted(dist.items(), key=lambda x: x[1], reverse=True):
        bar = '█' * count
        print(f"{Fore.CYAN}   {category:20} {Fore.YELLOW}{count:3} {Fore.GREEN}{bar}")
    
    # Sample Clauses
    clauses = doc['clauses']
    print(f"\n{Fore.GREEN}📑 EXTRACTED CLAUSES (showing first 10):")
    print(f"{Fore.CYAN}{'-'*80}")
    
    for idx, clause in enumerate(clauses[:10], 1):
        print(f"\n{Fore.WHITE}Clause {idx}/{len(clauses)}:")
        title = clause.get('clause_title') or "Untitled"
        number = clause.get('clause_number') or ""
        header = f"{number} {title}".strip()
        print(f"{Fore.CYAN}   Header:     {header}")
        print(f"{Fore.MAGENTA}   Category:   {clause['classification']} (Type: {clause.get('clause_type') or 'N/A'})")
        print(f"{Fore.MAGENTA}   Confidence: {clause['confidence']:.2f}")
        print(f"{Fore.GREEN}   Words:      {clause.get('word_count', 0)}")
        print(f"{Fore.YELLOW}   Text:       {clause['text'][:200]}...")
        print(f"{Fore.CYAN}{'-'*80}")
    
    if len(clauses) > 10:
        print(f"\n{Fore.GREEN}... and {len(clauses) - 10} more clauses")
    
    print(f"\n{Fore.GREEN}✓ Processing completed successfully!")
    print(f"{Fore.CYAN}{'='*80}\n")


if __name__ == "__main__":
    output_dir = Path("output_results")
    
    # Find all processed JSON files
    json_files = list(output_dir.glob("*_processed.json"))
    
    if not json_files:
        print(f"{Fore.RED}No processed documents found!")
        sys.exit(1)
    
    print(f"\n{Fore.GREEN}Found {len(json_files)} processed document(s):\n")
    for idx, file in enumerate(json_files, 1):
        print(f"{Fore.YELLOW}  {idx}. {file.name}")
    
    # View the first one (or all)
    for json_file in json_files:
        view_processed_document(json_file)
