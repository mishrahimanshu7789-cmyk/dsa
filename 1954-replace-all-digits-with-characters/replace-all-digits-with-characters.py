class Solution(object):
    def replaceDigits(self, s):
        res = ""

        for i in range(len(s)):
            if s[i].isdigit():
                res = res + chr(ord(s[i-1]) + int(s[i]))
            else:
                res = res + s[i]

        return res