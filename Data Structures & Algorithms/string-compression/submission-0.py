class Solution:
    def compress(self, chars: List[str]) -> int:
        j = k = 0 
        chars.append('א')
        for i in range(1,len(chars)):
            if chars[i] != chars[i - 1]:
                chars[k] = chars[i - 1]
                length = i - j
                j = i
                k += 1
                if length > 1:
                    digits  = list(str(length))
                    cnt_digits = len(digits)
                    chars[k:k + cnt_digits]=digits
                    k += cnt_digits
        chars.pop()
        return k




        