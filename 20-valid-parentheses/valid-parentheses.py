class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
             if i == "(" or i == "[" or i == "{":
                stack.append(i)
            

             if i == ")" and (not stack or stack[-1] != "("):
                return False
             elif i == ")" and stack[-1] == "(":
                stack.pop()
            
             if i == "}" and (not stack or stack[-1] != "{"):
                return False
             elif i == "}" and stack[-1] == "{":
                stack.pop()

             if i == "]" and (not stack or stack[-1] != "["):
                return False
             elif i == "]" and stack[-1] == "[":
                stack.pop()

        return True if not stack  else False

            