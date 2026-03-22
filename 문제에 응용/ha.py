def solution(input_string):
    answer = ''
    stack = []
    for char in input_string:
        while stack and stack[-1] == char:
            stack.pop()

    return answer