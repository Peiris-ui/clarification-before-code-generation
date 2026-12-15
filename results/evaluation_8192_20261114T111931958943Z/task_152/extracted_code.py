def decode(encoded: str, original: str, message: str) -> str:
    # Build mapping from encoded to original characters
    mapping = {}
    
    for e_char, o_char in zip(encoded, original):
        if e_char in mapping:
            if mapping[e_char] != o_char:
                return "Failed"
        else:
            mapping[e_char] = o_char
    
    # Decode the message using the mapping
    decoded_chars = []
    for char in message:
        if char in mapping:
            decoded_chars.append(mapping[char])
        else:
            return "Failed"
    
    return "".join(decoded_chars)