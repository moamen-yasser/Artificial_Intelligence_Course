"""
NLP - Tokenization in practice
1) Take the first sentence of a corpus file
2) Tokenize with str.split()
3) Tokenize with a regular expression
4) Tokenize with NLTK word_tokenize
5) Lowercase the tokens and build a sorted vocabulary

Install once:  pip install nltk
Run:           python 02_tokenization.py
"""
import re
import nltk

nltk.download("webtext", quiet=True)
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)     # needed by newer NLTK versions

from nltk.corpus import webtext
from nltk import word_tokenize

# ------------------------------------------------------------ 1) first sentence
sentence = webtext.raw("pirates.txt").split("\n")[0]    # first line of the file
print("Sentence:")
print(sentence)

# ------------------------------------------------------------ 2) split on spaces
print("\n1) str.split():")
print(sentence.split())
# punctuation stays stuck to words: 'CARRIBEAN:'  'CHEST,'

# ------------------------------------------------------------ 3) regular expression
sentence = "Mr. Sherwood said reaction to Sea Containers' proposal has been \"very positive.\""
print("\nNew sentence:")
print(sentence)


def regex_tokenize(text):
    # split on runs of: - space . , : ; ! ? ' ( ) [ ]
    # the brackets ( ) around the pattern keep the separators in the result
    tokens = re.split(r"([-\s.,;!?'()\[\]])+", text)
    # drop empty strings and pure separators (dash, space, tab, newline)
    return [x for x in tokens if x != "" and x not in "- \t\n"]


print("\n2) Regular expression:")
print(regex_tokenize(sentence))

# ------------------------------------------------------------ 4) NLTK
tokens = word_tokenize(sentence)
print("\n3) NLTK word_tokenize:")
print(tokens)
# keeps 'Mr.' as one token and turns the double quotes into `` and ''

# ------------------------------------------------------------ 5) normalize and vocabulary
words = [w.lower() for w in tokens]
print("\nLowercase:")
print(words)

vocab = sorted(set(words))          # set removes duplicates, sorted orders them
print("\nVocabulary (sorted, unique):")
print(vocab)
print("Tokens:", len(words), "| Vocabulary size:", len(vocab))