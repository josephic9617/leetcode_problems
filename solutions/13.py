def romanToInt(s: str) -> int:
    # 1. Map each Roman symbol to its integer value
    roman_map = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    total = 0
    n = len(s)
    
    # 2. Iterate through the string
    for i in range(n):
        current_val = roman_map[s[i]]
        
        # Check if there is a next character to compare
        if i < n - 1:
            next_val = roman_map[s[i+1]]
            
            # Substraction rule: if current < next, substract current
            if current_val < next_val:
                total -= current_val
            else:
                total += current_val
                
        else:
            # Last character is always added
            total += current_val
            
    return total
    
# Example usage
print(romanToInt("MCMXCIV")) # Output: 1994
