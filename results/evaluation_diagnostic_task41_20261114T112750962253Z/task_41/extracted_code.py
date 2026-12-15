def expand_string(input: str, p1: int, p2: int, p3: int) -> str:
    result = []
    i = 0
    n = len(input)
    
    while i < n:
        if input[i] == '-':
            # Check if this is a valid expansion point
            left_char = input[i-1]
            right_char = input[i+1]
            
            # Check if both sides are same type (both letters or both digits)
            left_is_letter = left_char.isalpha() and left_char.islower()
            right_is_letter = right_char.isalpha() and right_char.islower()
            left_is_digit = left_char.isdigit()
            right_is_digit = right_char.isdigit()
            
            same_type = (left_is_letter and right_is_letter) or (left_is_digit and right_is_digit)
            
            if same_type:
                # Check ASCII order
                if ord(right_char) > ord(left_char):
                    # Check if they are consecutive
                    if ord(right_char) == ord(left_char) + 1:
                        # Just concatenate, remove dash
                        result.append(left_char)
                        result.append(right_char)
                        i += 2  # Skip the dash and right char
                    else:
                        # Expand based on p1, p2, p3
                        if p1 == 3:
                            # Fill with asterisks
                            count = ord(right_char) - ord(left_char) - 1
                            result.append('*' * (count * p2))
                        elif left_is_letter:
                            # Generate characters between left and right
                            chars = []
                            for c in range(ord(left_char) + 1, ord(right_char)):
                                if p1 == 1:
                                    chars.append(chr(c).lower())
                                elif p1 == 2:
                                    chars.append(chr(c).upper())
                                else:
                                    chars.append('*')
                            
                            # Apply p3 (reverse order)
                            if p3 == 2:
                                chars = chars[::-1]
                            
                            # Apply p2 (repetition)
                            expanded = ''.join(char * p2 for char in chars)
                            result.append(expanded)
                        else:
                            # Both digits
                            count = ord(right_char) - ord(left_char) - 1
                            if p1 == 3:
                                result.append('*' * (count * p2))
                            else:
                                expanded = ''
                                for c in range(ord(left_char) + 1, ord(right_char)):
                                    expanded += chr(c) * p2
                                result.append(expanded)
                        
                        i += 3  # Skip left char, dash, right char
                else:
                    # Right <= Left, keep the dash
                    result.append(input[i-1])
                    result.append('-')
                    result.append(input[i+1])
                    i += 2
            else:
                # Different types, keep the dash
                result.append(input[i-1])
                result.append('-')
                result.append(input[i+1])
                i += 2
        else:
            result.append(input[i])
            i += 1
    
    return ''.join(result)