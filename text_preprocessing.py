# ================================
# IMPORT LIBRARIES
# ================================

import re
import string
import pandas as pd
import nltk
import contractions
import emoji
import spacy

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from autocorrect import Speller


"""
Raw Text
   ↓
Lowercase
   ↓
HTML / URL Removal
   ↓
Contractions
   ↓
Punctuation / Emoji
   ↓
Tokenize
   ↓
Chat Expansion
   ↓
Spell Check
   ↓
Stopwords
   ↓
Lemmatization
   ↓
Final Clean Text

"""

# ================================
# DOWNLOAD NLTK DATA (ONCE)
# ================================

nltk.download("punkt")
nltk.download("stopwords")


# ================================
# LOAD SPACY MODEL (ONLY ONCE)
# ================================

# Run once if needed:
# python -m spacy download en_core_web_sm

nlp = spacy.load("en_core_web_sm")

'''
spaCy Model provides:
- Tokenization
- POS tagging
- Lemmatization
- Stopwords
'''


# ================================
# INITIALIZE TOOLS
# ================================

# NLTK Stopwords
stop_words = set(stopwords.words("english"))

# Spelling Corrector
spell = Speller(lang="en")


# Custom Stopwords (Domain-specific)
custom_stopwords = set([
    "movie", "film", "story", "character", "scene"
])


# ================================
# CHAT / ABBREVIATION DICTIONARY
# ================================

chat_dict = {
    "u": "you",
    "r": "are",
    "lol": "laughing",
    "omg": "oh my god",
    "idk": "i do not know",
    "btw": "by the way",
    "gr8": "great",
    "b4": "before",
    "l8r": "later"
}


# ================================
# PREPROCESSING FUNCTION
# ================================

def preprocess_text(text: str) -> str:
    """
    Clean and preprocess TMDB movie descriptions
    for NLP / ML tasks.
    """

    # --------------------------------
    # 1. Convert to String (Safety)
    # --------------------------------
    text = str(text)

    # --------------------------------
    # 2. Lowercase
    # --------------------------------
    text = text.lower()

    # --------------------------------
    # 3. Remove HTML Tags
    # --------------------------------
    text = re.sub(r"<.*?>", "", text)

    # --------------------------------
    # 4. Remove URLs
    # --------------------------------
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)

    # --------------------------------
    # 5. Expand Contractions
    # --------------------------------
    text = contractions.fix(text)

    # --------------------------------
    # 6. Remove Punctuation
    # --------------------------------
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # --------------------------------
    # 7. Remove Emojis
    # --------------------------------
    text = emoji.replace_emoji(text, replace="")

    # --------------------------------
    # 8. Remove Extra Spaces
    # --------------------------------
    text = re.sub(r"\s+", " ", text).strip()

    # --------------------------------
    # 9. Tokenization (NLTK)
    # --------------------------------
    tokens = word_tokenize(text)

    # --------------------------------
    # 10. Replace Chat Abbreviations
    # --------------------------------
    tokens = [
        chat_dict.get(word, word)
        for word in tokens
    ]

    # --------------------------------
    # 11. Spelling Correction
    # --------------------------------
    tokens = [
        spell(word)
        for word in tokens
    ]

    # --------------------------------
    # 12. Remove Stopwords & Short Words
    # --------------------------------
    tokens = [
        word for word in tokens
        if word not in stop_words
        and word not in custom_stopwords
        and len(word) > 2
        and not word.isdigit()
    ]

    # --------------------------------
    # 13. spaCy Lemmatization
    # --------------------------------
    doc = nlp(" ".join(tokens))

    tokens = [
        token.lemma_
        for token in doc
    ]

    # --------------------------------
    # 14. Rejoin Tokens
    # --------------------------------
    clean_text = " ".join(tokens)

    return clean_text
