from morse.mapping import MORSE

REVERSE_MORSE = {value: key for key, value in MORSE.items()}


def decode_word(word):
    """Decode a single Morse word into text."""
    letters = word.strip().split()
    return "".join(REVERSE_MORSE[letter] for letter in letters)


def decode(morse_text):
    """Decode Morse code into text."""
    words = morse_text.split("|")
    return " ".join(decode_word(word) for word in words)