class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31
        
        s = s.lstrip()
        if not s:
            return 0
            
        i = 0
        sign = 1
        
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1

        res = 0
        while i < len(s) and s[i].isdigit():
            digit = int(s[i])

            if res > INT_MAX // 10 or (res == INT_MAX // 10 and digit > INT_MAX % 10):
                return INT_MAX if sign == 1 else INT_MIN
            
            res = res * 10 + digit
            i += 1

        return res * sign