"""
NLP - Frequency analysis
1) List the books in the Gutenberg corpus with their first 100 characters
2) Count every token in "Emma" with FreqDist
3) Print the most frequent words, with and without punctuation and stop words

Install once:  pip install nltk
Run:           python 03_frequency_analysis.py
"""
import nltk

nltk.download("gutenberg", quiet=True)
nltk.download("stopwords", quiet=True)

from nltk.corpus import gutenberg, stopwords

# ------------------------------------------------------------ 1) the corpus
print("Books in the Gutenberg corpus:")
for fileid in gutenberg.fileids():
    first_100 = gutenberg.raw(fileid)[:100].replace("\n", " ")
    print(f"  {fileid:25} {first_100[:60]}...")

# ------------------------------------------------------------ 2) frequency distribution
emma = gutenberg.words("austen-emma.txt")
fdist1 = nltk.FreqDist(emma)
print("\nTotal tokens in Emma:", len(emma))
print("Different tokens     :", len(fdist1))
print("Count of 'Emma'      :", fdist1["Emma"])

# ------------------------------------------------------------ 3) most common
print("\nTop 20 tokens (everything):")
for word, count in fdist1.most_common(20):
    print(f"  {word!r:10} {count}")

# Task from the section: print the 50 most frequent words with their counts
print("\nTop 50 tokens:")
print(fdist1.most_common(50))

# The top of the list is punctuation and small words. Clean it:
stop = set(stopwords.words("english"))
content_words = [w.lower() for w in emma if w.isalpha() and w.lower() not in stop]
fdist2 = nltk.FreqDist(content_words)
print("\nTop 15 content words (no punctuation, no stop words):")
for word, count in fdist2.most_common(15):
    print(f"  {word:10} {count}")
