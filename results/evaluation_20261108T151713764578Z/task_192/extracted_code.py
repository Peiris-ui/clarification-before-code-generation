def number_to_words(num: int) -> str:
    """
    Convert a non-negative integer to its English representation.

    Args:
        num: The number to be converted.

    Returns:
        The English representation of the number.

    Examples:
        >>> number_to_words(123)
        'One Hundred Twenty Three'

        >>> number_to_words(12345)
        'Twelve Thousand Three Hundred Forty Five'

        >>> number_to_words(1234567)
        'One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven'
    """
    if num < 0:
        raise ValueError("Number must be non-negative")
    
    if num == 0:
        return "Zero"
    
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", 
             "Seventeen", "Eighteen", "Nineteen"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
    
    scales = ["", "Thousand", "Million", "Billion"]
    
    def convert_chunk(n: int) -> str:
        """Convert a 3-digit chunk to words."""
        if n == 0:
            return ""
        
        result = []
        
        # Hundreds place
        if n >= 100:
            result.append(ones[n // 100])
            result.append("Hundred")
            n %= 100
        
        # Tens and ones
        if n >= 20:
            result.append(tens[n // 10])
            if n % 10 != 0:
                result.append(ones[n % 10])
        elif n >= 10:
            result.append(teens[n - 10])
        
        return " ".join(result)
    
    result = []
    i = 0
    
    while num > 0:
        chunk = num % 1000
        if chunk != 0:
            chunk_words = convert_chunk(chunk)
            if scales[i]:
                chunk_words += " " + scales[i]
            result.append(chunk_words)
        num //= 1000
        i += 1
    
    return " ".join(result[::-1])