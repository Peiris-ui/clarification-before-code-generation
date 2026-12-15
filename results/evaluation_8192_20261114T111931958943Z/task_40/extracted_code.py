def decipher(encryptedMessage: str, originalMessage: str, toTranslate: str) -> str:
    # Build the cipher mapping from originalMessage to encryptedMessage
    cipher = {}
    
    # Check if lengths match (they should for valid encryption)
    if len(originalMessage) != len(encryptedMessage):
        return 'Failed'
    
    # Build the mapping and check for contradictions
    for orig_char, enc_char in zip(originalMessage, encryptedMessage):
        if orig_char in cipher:
            # Same original letter maps to different encrypted letter - contradiction
            if cipher[orig_char] != enc_char:
                return 'Failed'
        else:
            # Check if this encrypted letter is already mapped from another original letter
            for other_orig, other_enc in cipher.items():
                if other_enc == enc_char:
                    # Different original letters map to same encrypted letter - contradiction
                    return 'Failed'
            cipher[orig_char] = enc_char
    
    # Check if all 26 uppercase letters have been mapped
    if len(cipher) < 26:
        return 'Failed'
    
    # Decrypt the toTranslate message using the cipher
    result = []
    for char in toTranslate:
        if char not in cipher.values():
            # This encrypted character has no corresponding original letter
            return 'Failed'
        result.append(cipher[char])
    
    return ''.join(result)