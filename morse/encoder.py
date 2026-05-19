from morse.mapping import MORSE


def encode_word(word):
    """Encode a single word into Morse code."""
    letters = []
    for char in word.upper():
        if char in MORSE:
            letters.append(MORSE[char])
    return " ".join(letters)


def encode(text):
    """Encode text into Morse code."""
    words = text.split()
    return "|".join(encode_word(word) for word in words)