class Lonely(object):
    def lonely(self, s):
        finished = set()
        lonely = set()
        prev = None

        for char in s:
            if char == prev:
                continue
            if prev is not None:
                finished.add(prev)
            if char in finished:
                lonely.add(char)
            prev = char

        answer = ''.join(sorted(lonely))
        return answer if answer else "N"


lonely = Lonely()
print(lonely.lonely("edeaaabbccd"))  # "de"
print(lonely.lonely("eeddee"))       # "e"
print(lonely.lonely("string"))       # "N"
print(lonely.lonely("zbzbz"))        # "bz"
print(lonely.lonely("eeddeede"))     # "de"


def solution(input_string):
    finished = set()
    lonely = set()
    prev = None

    for char in input_string:
        if char == prev:
            continue
        if prev is not None:
            finished.add(prev)
        if char in finished:
            lonely.add(char)
        prev = char

    answer = ''.join(sorted(lonely))
    return answer if answer else "N"