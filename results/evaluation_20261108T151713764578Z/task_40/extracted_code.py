def decipher(encryptedMessage: str, originalMessage: str, toTranslate: str) -> str:
    # Build cipher mapping from originalMessage to encryptedMessage
    cipher = {}
    
    # Check if lengths match (they should for valid encryption)
    if len(originalMessage) != len(encryptedMessage):
        return 'Failed'
    
    # Build the mapping and check for contradictions
    for orig_char, enc_char in zip(originalMessage, encryptedMessage):
        if orig_char in cipher:
            # If we've seen this original letter before, it must map to the same encrypted letter
            if cipher[orig_char] != enc_char:
                return 'Failed'
        else:
            # Check if this encrypted letter is already mapped from a different original letter
            for other_orig in cipher:
                if cipher[other_orig] == enc_char:
                    return 'Failed'
            cipher[orig_char] = enc_char
    
    # Check if all 26 letters have been mapped
    if len(cipher) < 26:
        return 'Failed'
    
    # Decrypt the toTranslate message using the cipher
    result = []
    for char in toTranslate:
        if char not in cipher.values():
            return 'Failed'
        result.append(cipher[char])
    
    return ''.join(result)