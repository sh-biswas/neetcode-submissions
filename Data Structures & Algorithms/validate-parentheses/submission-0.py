class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictionary = {'{':'}', '[':']', '(':')'}
        for character in s:
            if len(stack) == 0:
                stack.append(character)
            else:
                opener = stack[-1]
                if opener in dictionary and dictionary[opener] == character:
                    stack.pop(-1)  
                else:
                    stack.append(character)
        # end of algorithm
        return (len(stack) == 0)