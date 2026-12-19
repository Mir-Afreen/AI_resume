import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")
nltk.download('averaged_perceptron_tagger_eng')



# Initialize NLP tools
stop_words = set(stopwords.words("english"))

# Keep negation words because they can change meaning
stop_words = stop_words - {"no", "not", "nor"}

lemmatizer = WordNetLemmatizer()


# Convert POS tags into WordNet format
def get_wordnet_pos(tag):

    if tag.startswith("J"):
        return "a"

    elif tag.startswith("V"):
        return "v"

    elif tag.startswith("N"):
        return "n"

    elif tag.startswith("R"):
        return "r"

    return "n"


def preprocess_text(text):

    # 1. Convert text to lowercase
    text = text.lower()

    # 2. Extract words while preserving technical terms
    tokens = re.findall(
        r"[a-z0-9]+(?:[+#.][a-z0-9+#.]*)*",
        text
    )

    # 3. Remove stopwords
    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    # 4. Identify grammatical categories
    tagged_words = pos_tag(tokens)

    # 5. Apply lemmatization
    processed_words = []

    for word, tag in tagged_words:

        pos = get_wordnet_pos(tag)

        lemma = lemmatizer.lemmatize(word, pos)

        processed_words.append(lemma)

    return processed_words
