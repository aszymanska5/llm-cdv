"""Intentionally faulty copy used to check whether the tests catch a bug."""


def chunk_text(text, max_words):
    if max_words <= 0:
        raise ValueError("max_words must be greater than zero")

    words = text.split()
    chunks = [
        " ".join(words[start : start + max_words])
        for start in range(0, len(words), max_words)
    ]
    return chunks[:-1]  # Intentional bug: drops the final chunk.
