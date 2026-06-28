import re


def normalize_text(text: str) -> str:
    text = text.lower().strip()

    # remove punctuation
    text = re.sub(r"[^a-z0-9 ]", "", text)

    # collapse multiple spaces
    text = re.sub(r"\s+", " ", text)

    # remove dosage units
    text = text.replace(" mg", "")
    text = text.replace("ml", "")
    text = text.replace("tablet", "")
    text = text.replace("tablets", "")

    return text.strip()