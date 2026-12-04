class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid_pairs ={
            ')':'(',
            ']':'[',
            '}':'{'
        }
        starts = ['(', '{', '[']
        ends = [')', '}', ']']

        if len(s) <= 1:
            return False

        for i in range(len(s)):
            if s[i] in starts:
                stack.append(s[i])
            elif s[i] in ends:
                # check if there is anything in the stack to begin with
                if stack:
                    if valid_pairs[s[i]] == stack[-1]:
                        stack.pop()
                    else:
                        return False
                # checked an end but no start, return false
                else:
                    return False

        # stack should be empty at the end
        if stack:
            return False

        return True

