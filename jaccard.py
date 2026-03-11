#!/usr/bin/env python3
"""Jaccard similarity and distance — set-based text comparison."""
import sys, re

def shingle(text, k=3):
    words = re.findall(r'\w+', text.lower())
    return set(tuple(words[i:i+k]) for i in range(len(words)-k+1))

def jaccard_sim(a, b):
    if not a and not b: return 1.0
    return len(a & b) / len(a | b) if a | b else 0.0

def jaccard_dist(a, b): return 1.0 - jaccard_sim(a, b)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        texts = ["the quick brown fox", "the quick brown dog", "a slow red cat"]
        for i in range(len(texts)):
            for j in range(i+1, len(texts)):
                s = jaccard_sim(shingle(texts[i], 2), shingle(texts[j], 2))
                print(f"  {texts[i]!r} vs {texts[j]!r}: {s:.3f}")
    else:
        a, b = shingle(sys.argv[1]), shingle(sys.argv[2])
        print(f"Jaccard similarity: {jaccard_sim(a, b):.4f}")
        print(f"Jaccard distance:   {jaccard_dist(a, b):.4f}")
