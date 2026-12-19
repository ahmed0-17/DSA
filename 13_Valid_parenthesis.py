def valid_parenthesis(s:str)->bool:
    stack=[]
    pairs = {')': '(', ']': '[', '}': '{'}
    for i in s:
        if i in pairs:
            if not stack or stack.pop() != pairs[i]:
                return False
        else:
            stack.append(i)
                
    return len(stack) == 0            

                
# payload={"user": {"roles": ["admin", "editor"], "flags": (True, False)}}   
        
# brackets_only = "".join(ch for ch in payload if ch in "()[]{}")
# is_valid = valid_parenthesis(brackets_only)
# print(is_valid)