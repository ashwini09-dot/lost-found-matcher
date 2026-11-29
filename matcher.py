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

def match_reports(lost, found):
    """Compare a lost report with a found report and return a score and details."""
    score = 0

    category_match = normalize(lost["category"]) == normalize(found["category"])
    if category_match:
        score += 30

    location_match = normalize(lost["location"]) == normalize(found["location"])
    if location_match:
        score += 30

    lost_words = get_keywords(lost["description"])
    found_words = get_keywords(found["description"])
    common = lost_words & found_words
    all_words = lost_words | found_words

    ratio = len(common) / len(all_words) if all_words else 0
    score += round(ratio * 40)

    if ratio == 0:
        keyword_match = "None"
    elif ratio < 0.8:
        keyword_match = "Partial"
    else:
        keyword_match = "Strong"

    return {
        "lost_id": lost["id"],
        "found_id": found["id"],
        "category_match": category_match,
        "location_match": location_match,
        "keyword_match": keyword_match,
        "common_keywords": sorted(common),
        "score": score,
    }
if __name__ == "__main__":
    lost = {"id": "L101", "category": "Electronics", "description": "Black wireless earbuds",
            "location": "Metro Station", "date": "2026-09-15"}
    found = {"id": "F205", "category": "Electronics", "description": "Black wireless earbuds case",
             "location": "Metro Station", "date": "2026-09-15"}
    other = {"id": "F300", "category": "Wallet", "description": "Brown leather wallet",
             "location": "Library", "date": "2026-09-14"}

    print(match_reports(lost, found))
    print(match_reports(lost, other))