import re

STOP_WORDS = {
    "the","and","for","with","from","this","that","are","was",
    "have","has","had","you","your","will","shall","into","onto",
    "using","used","etc"
}

def extract_keywords(text: str):
    words = re.findall(r"[a-zA-Z]{3,}", text)
    keywords = set()

    for word in words:
        word = word.lower()
        if word not in STOP_WORDS:
            keywords.add(word)

    return sorted(list(keywords))
