class Solution(object):
    def isValid(self, s):
        stack = []
        for i in range(len(s)):
            if s[i]=="[" or s[i] == "{" or s[i] == "(":
                stack.append(s[i])
            else :
                if not stack:
                    return False 
                if stack[-1] == "{" and s[i] == "}":
                    stack.pop()
                elif stack[-1] == "(" and s[i] ==")":
                    stack.pop()
                elif stack[-1] == "[" and s[i] =="]":
                    stack.pop()
                else :
                    return False
        if len(stack) == 0 :
            return True
        else :
            return False