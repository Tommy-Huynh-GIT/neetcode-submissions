class Solution:
    def isValid(self, s: str) -> bool:
        #array implementation of a stack
        #map of closing to opening brackets

        #everytime you hit a open, append that to the stack, once you hit a close, reference that to the closeopen hashmap, and see if the value matches the peek of the stack, if it does pop from the stack and keep going, by the end return stack.isEmpty()

        stack = []
        close_to_open = {']' : '[', ')' : '(', '}' : '{'}

        for ch in s:
            if ch in close_to_open:
                #checks if stack isn't null and last element is the
                #relative opening statement
                if stack and stack[-1] == close_to_open[ch]:
                    stack.pop()
                else:
                    return False

            else:
                stack.append(ch)

        return True if not stack else False
        