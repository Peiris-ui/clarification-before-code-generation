def decode(encoded: str, original: str, message: str) -> str:
    if len(encoded) != len(original):
        return "Failed"
    
    # Build mapping from encoded to original
    mapping = {}
    
    for enc_char, orig_char in zip(encoded, original):
        if enc_char in mapping:
            # Check for contradiction
            if mapping[enc_char] != orig_char:
                return "Failed"
        else:
            mapping[enc_char] = orig_char
    
    # Decode the message
    decoded_chars = []
    for char in message:
        if char not in mapping:
            return "Failed"
        decoded_chars.append(mapping[char])
    
    return ''.join(decoded_chars)