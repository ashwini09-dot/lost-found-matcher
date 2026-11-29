import re

STOPWORDS = {"a", "an", "the", "with", "and", "of", "in", "on", "my", "near", "at"}


def normalize(text):
    """Lowercase, remove punctuation, and collapse extra spaces."""
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", "", text)   # remove anything that is not a letter, digit or space
    text = re.sub(r"\s+", " ", text)          # collapse many spaces into one
    return text


def get_keywords(text):
    """Return the set of meaningful words in a text."""
    words = normalize(text).split()
    return {word for word in words if word not in STOPWORDS}


if __name__ == "__main__":
    print(repr(normalize("  Black   WIRELESS Earbuds!! ")))

    lost = get_keywords("Black wireless earbuds")
    found = get_keywords("Black wireless earbuds case")
    print("Lost keywords: ", lost)
    print("Found keywords:", found)
    print("Common:        ", lost & found)
    print("All words:     ", lost | found)