"""Split text into chunks containing at most a specified number of words."""


def chunk_text(text, max_words):
    """Return consecutive chunks of text, each containing at most max_words words.

    Words are separated using ``str.split()`` and joined with a single space.
    Their order, spelling, and punctuation are preserved.
    """
    if max_words <= 0:
        raise ValueError("max_words must be greater than zero")

    words = text.split()
    return [
        " ".join(words[start : start + max_words])
        for start in range(0, len(words), max_words)
    ]
