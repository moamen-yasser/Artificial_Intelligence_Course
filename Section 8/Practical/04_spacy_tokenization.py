"""
NLP - Tokenization with spaCy
Doc and Token objects, token attributes, indexing and slicing a Doc,
and how spaCy handles contractions, punctuation, emails, URLs,
units, money, abbreviations and Arabic text.

Install once:
    pip install -U spacy
    python -m spacy download en_core_web_sm
Run:
    python 04_spacy_tokenization.py
"""
import spacy

nlp = spacy.load("en_core_web_sm")      # small English pipeline


def show(doc, sep=" | "):
    print(sep.join(token.text for token in doc))


# ------------------------------------------------------------ 1) Doc object
doc = nlp("Tesla is looking at buying U.S. startup for $69 million")
print(type(doc))                         # <class 'spacy.tokens.doc.Doc'>

# ------------------------------------------------------------ 2) token attributes
print(f"\n{'text':10} {'shape_':8} {'is_alpha':9} {'is_stop'}")
for token in doc:
    print(f"{token.text:10} {token.shape_:8} {str(token.is_alpha):9} {token.is_stop}")
# shape_: X = capital letter, x = small letter, d = digit (long runs are cut to 4)

# ------------------------------------------------------------ 3) indexing and slicing
print("\nFirst 8 tokens:", [doc[i] for i in range(8)])

doc2 = nlp(
    'Although commmonly attributed to John Lennon from his song "Beautiful Boy", '
    'the phrase "Life is what happens to us while we are making other plans" was '
    "written by cartoonist Allen Saunders and published in Reader's Digest in 1957, "
    "when Lennon was 17."
)
life_quote = doc2[17:29]                 # a slice of a Doc is a Span
print("Slice:", life_quote)
print(type(life_quote))

# ------------------------------------------------------------ 4) prefixes, suffixes, exceptions
mystring = '"We\'re moving to L.A.!"'
print("\n" + mystring)
show(nlp(mystring))                      # " | We | 're | moving | to | L.A. | ! | "

doc4 = nlp("We're here to help! Send snail-mail, email support@oursite.com "
           "or visit us at http://www.oursite.com!")
print()
show(doc4)                               # the email and the URL stay whole

doc5 = nlp("A 5km NYC cab ride costs $10.30")
print()
show(doc5)                               # 5 | km   and   $ | 10.30

doc6 = nlp("Let's visit St. Louis in the U.S. next year.")
print()
show(doc6)                               # St. and U.S. are kept as one token

# ------------------------------------------------------------ 5) Arabic text
# A blank Arabic tokenizer (no model download needed)
nlp_ar = spacy.blank("ar")
doc7 = nlp_ar("يمكنك مراسلتنا على البريد الإلكتروني للشركة هو info@hp.com "
              "او تصفح موقع الشركة وهو www.hp.com")
print()
show(doc7)
print("Number of Arabic tokens:", len(doc7))
