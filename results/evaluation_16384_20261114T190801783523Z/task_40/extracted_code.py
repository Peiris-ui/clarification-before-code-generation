def decipher(encryptedMessage: str, originalMessage: str, toTranslate: str) -> str:
    # Build cipher mapping from originalMessage to encryptedMessage
    cipher = {}
    
    for orig_char, enc_char in zip(originalMessage, encryptedMessage):
        if orig_char in cipher:
            # Contradiction: same original letter maps to different encrypted letter
            if cipher[orig_char] != enc_char:
                return 'Failed'
        else:
            cipher[orig_char] = enc_char
    
    # Check for contradictions in the mapping (one-to-one requirement)
    values = list(cipher.values())
    if len(values) != len(set(values)):
        return 'Failed'
    
    # Check if all 26 letters appeared in originalMessage
    if len(cipher) < 26:
        return 'Failed'
    
    # Decrypt the toTranslate message using the cipher mapping
    result = []
    for char in toTranslate:
        if char not in cipher.values():
            return 'Failed'
        result.append(cipher[char])
    
    return ''.join(result)