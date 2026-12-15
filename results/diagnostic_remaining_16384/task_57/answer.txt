from typing import List

MORSE_CODE = {
    'a': '.-', 'b': '-...', 'c': '-.-.', 'd': '-..', 'e': '.', 'f': '..-.',
    'g': '--.', 'h': '....', 'i': '..', 'j': '.---', 'k': '-.-', 'l': '.-..',
    'm': '--', 'n': '-.', 'o': '---', 'p': '.--.', 'q': '--.-', 'r': '.-.',
    's': '...', 't': '-', 'u': '..-', 'v': '...-', 'w': '.--', 'x': '-..-',
    'y': '-.--', 'z': '--..'
}

def unique_morse_representations(words: List[str]) -> int:
    """Count the number of unique Morse code translations of words.

    Args:
        words: List of strings representing words.

    Returns:
        The number of unique Morse code translations.

    Example:
        >>> unique_morse_representations(["gin", "zen", "gig", "msg"])
        2
    """
    morse_set = set()
    for word in words:
        translation = "".join(MORSE_CODE[char] for char in word)
        morse_set.add(translation)
    return len(morse_set)