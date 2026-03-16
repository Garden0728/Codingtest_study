##문제 : (),{}, [] 를 포함하고 있는 문자열 s가 포함 되어있을 때 괄호가 유효한지 아닌지 판별
#제약조건 1<=s.length<=10^4, 문자열 s는 ()[]{} 괄호 들로만 구성되어있다.

def isValid(s):
    stack = []
    for i in s:
        if i == "(":
            stack.append(")")
        elif i == "[":
            stack.append(']')
        elif i == "{":
            stack.append("}")
        elif not stack or stack.pop() != i:
            return False
    return not stack


isValid("[({{}})]")