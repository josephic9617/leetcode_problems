

def intToRoman(num: int) -> str:
    value_map = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    
    roman_numeral = ""
    
    for value, symbol in value_map:
        count = num // value
        if count > 0:
            roman_numeral += symbol * count
            num %= value
            
    return roman_numeral
    
print(f"3749 -> {intToRoman(3749)}")  # Output: "MMMDCCXLIX"
print(f"58   -> {intToRoman(58)}")    # Output: "LVIII"
print(f"1994 -> {intToRoman(1994)}")  # Output: "MCMXCIV"
