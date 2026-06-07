import os
import re
from src.preprocess import normalize
from src.exact import kmp_search
from src.similarity import ngram_set, jaccard

def main():
    print("=== Plagiarism Detector ===")
    
    # 1. Read the input files
    try:
        with open("documents/original.txt", "r", encoding="utf-8") as f1:
            original = f1.read()
        with open("documents/submitted.txt", "r", encoding="utf-8") as f2:
            submitted = f2.read()
    except FileNotFoundError:
        print("Error: Please make sure 'documents/original.txt' and 'documents/submitted.txt' exist.")
        return

    print("\nAnalyzing documents...")
    
    # 2. Normalize both texts
    norm_orig, _ = normalize(original)
    norm_sub, _ = normalize(submitted)
    
    # 3. FIX: Split by ALL punctuation (periods, commas, etc.) to isolate exact copied clauses
    raw_phrases = [p.strip() for p in re.split(r'[.,!?\n]', submitted) if len(p.split()) >= 4]
    
    exact_matches = 0
    total_words = len(norm_sub.split())
    matched_phrases = []

    # 4. Exact Matching using KMP
    for raw_phrase in raw_phrases:
        norm_phrase, _ = normalize(raw_phrase)
        if not norm_phrase: 
            continue
            
        # KMP will now successfully find these smaller exact clauses!
        matches = kmp_search(norm_orig, norm_phrase)
        if matches:
            exact_matches += len(norm_phrase.split())
            matched_phrases.append(raw_phrase)

    # Calculate exact coverage ratio
    exact_cov = exact_matches / max(1, total_words)

    # 5. Paraphrase Checking using N-Gram Jaccard Similarity
    set_orig = ngram_set(norm_orig, n=4)
    set_sub = ngram_set(norm_sub, n=4)
    jacc = jaccard(set_orig, set_sub)

    # 6. Final Blended Score 
    final_score = int(100 * ((0.7 * exact_cov) + (0.3 * jacc)))

    # 7. Output the Report to Terminal
    print(f"\n[RESULT] Overall Plagiarism Score: {final_score}%")
    print("-" * 40)
    print("Flagged Matches (Exact/Near-Exact):")
    if matched_phrases:
        for m in matched_phrases:
            print(f" -> '{m}'")
    else:
        print(" -> No significant exact matches found.")

if __name__ == "__main__":
    main()