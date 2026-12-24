"""
NLP - Getting started with NLTK
Downloading data, the NLTK book texts, concordance, similar words,
common contexts, dispersion plot and the webtext corpus.

Install once:  pip install nltk matplotlib
Run:           python 01_nltk_explore.py
"""
import nltk
import matplotlib.pyplot as plt

# Download the data used below (only the first run downloads; later runs skip it).
# nltk.download() with no argument opens the NLTK Downloader window instead.
for package in ["book", "webtext"]:
    nltk.download(package, quiet=True)

from nltk.book import *            # loads text1 ... text9 and prints the list of books
from nltk.corpus import webtext

print("\n----- text1 -----")
print(text1)                       # <Text: Moby Dick by Herman Melville 1851>

# Concordance: every place a word appears, with the words around it
print("\n----- concordance('monstrous') in Moby Dick -----")
text1.concordance("monstrous")

# Similar: words used in the same contexts as the given word
print("\n----- similar('monstrous') in Moby Dick -----")
text1.similar("monstrous")

# Common contexts: contexts shared by two words
print("\n----- common_contexts(['monstrous', 'very']) in Sense and Sensibility -----")
text2.common_contexts(["monstrous", "very"])

# Webtext corpus: raw text of a file and its length in characters
print("\n----- webtext: pirates.txt -----")
pirates = webtext.raw("pirates.txt")
print(pirates[:300])
print("...")
print("Number of characters:", len(pirates))

# Turn a corpus file into a Text object to use concordance on it
# (lines=5 shows only the first 5 matches)
print("\n----- concordance('Jack', lines=5) in pirates.txt -----")
text = nltk.Text(webtext.words("pirates.txt"))
text.concordance("Jack", lines=5)

# Dispersion plot: where words appear across the Inaugural Address corpus
# (opens a matplotlib window; close it to end the program)
# Newer NLTK versions only draw the plot, so plt.show() is needed to display it.
text4.dispersion_plot(["citizens", "democracy", "freedom", "duties", "America"])
plt.show()
